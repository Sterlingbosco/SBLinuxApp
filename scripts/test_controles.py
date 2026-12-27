"""Exemples justes et faux des contrôles de PR (TEST-OPS-001-01, 02, 04 et 12 ; 03 et 16 en partie)."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import documents  # noqa: E402

HOOK = Path(__file__).resolve().parents[1] / ".githooks/commit-msg"
FICHE = "docs/02_FUNCTIONAL_SPECIFICATIONS/a.md"


class Repository(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.git("init", "-q")

    def git(self, *command, **options):
        return subprocess.run(["git", "-c", "core.autocrlf=false", "-c", "core.safecrlf=false", *command],
                              cwd=self.root, check=True, capture_output=True, **options)

    def write(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))


class Documents(Repository):
    def errors(self, files, untracked=()):
        for path, text in files.items():
            self.write(path, text)
        self.git("add", "-A")
        for path in untracked:
            self.write(path, "x\n")
        return documents.check(self.root)[0]

    def refused(self, files, *expected, **options):
        errors = self.errors(files, **options)
        self.assertEqual(len(errors), len(expected), errors)
        for message, words in zip(errors, expected):
            for word in words:
                self.assertIn(word, message)

    def test_accepts_correct_documents(self):
        self.assertEqual(self.errors({
            "README.md": "# Été, l'essai\n\n## Même titre\n\n## Même titre\n\n"
                         "[a](#été-lessai) [b](#même-titre-1) [c](docs/) [d](docs/b.md#ici) ![i](i.png)\n"
                         "[e](/docs/b.md) [f](docs/b%2Emd \"Titre\") [g][ref] [h](https://exemple.invalid/x)\n\n"
                         "[ref]: docs/b.md\n\n`[x](absent.md)`\n\n```text\n[x](absent.md) TEST-ZZZ-001-01\n```\n",
            "docs/b.md": '<a id="ici"></a>\n\nTEST-AAA-001-01 et DEC-001, forme courte TEST-46.\n',
            FICHE: "| Tâche | Autre | Test |\n| --- | --- | --- |\n| T01 | x | TEST-AAA-001-01 |\n",
            documents.AUDIT: "| ID | État |\n| --- | --- |\n| DEC-001 | Acceptée |\n",
            "docs/Cahier_de_charge.md": "Une ligne  \nsuite\n",
            "windows.md": "Une ligne\r\n",
            "i.png": b"\x89PNG\0 \n",
        }), [])

    def test_refuses_wrong_links(self):
        self.refused({
            "README.md": "[a](absent.md)\n[b](docs/B.md)\n[c](docs/b.md#absente)\n[d](../dehors.md)\n[e](neuf.md)\n",
            "docs/b.md": "# B\n",
        }, ("README.md, ligne 1", "n'existe pas"), ("ligne 2", "docs/b.md"), ("ligne 3", "#absente"),
            ("ligne 4", "sort du dépôt"), ("ligne 5", "git add"), untracked=["neuf.md"])

    def test_links_never_reach_the_disk(self):
        links = ("/\\\\serveur\\x", "%5C%5Cserveur%5Cx", "/C:/x", "..\\..\\x", "a%00b")
        self.refused({"a.md": "".join(f"[x]({link})\n" for link in links)}, *[("sort du dépôt",)] * len(links))

    def test_refuses_unreadable_documents(self):
        self.refused({"a.md": "# A\n", "b.md": "](" * documents.MAX_LINE + "\n", "c.md": b"# C\0\n"},
                     ("b.md", "caractères"), ("c.md", "illisible"))

    def test_refuses_wrong_identifiers(self):
        self.refused({
            FICHE: "| T01 | TEST-AAA-001-01 | x |\n| T02 | TEST-AAA-001-01 | x |\n\nVoir DEC-999.\n",
        }, ("ligne 2", "déjà défini"), ("ligne 4", "DEC-999"))

    def test_refuses_leftover_text(self):
        self.refused({
            "a.md": "# A\nfin \n<<<<<<< HEAD\nTitre\n=======\n>>>>>>> autre\n```\ncode \n```\n",
        }, ("ligne 2", "espace"), ("ligne 3", "conflit"), ("ligne 6", "conflit"), ("ligne 8", "espace"))

    def test_untrusted_files_stay_data(self):
        self.refused({
            "a.md": "[x](::error::faux) [y](##[error]faux)\n",
            "gros.txt": "x" * (documents.MAX_BYTES + 1),
        }, ("gros.txt", "1 Mo"), (": :error: :",), ("## [error]",))
        self.assertNotIn("::", documents.safe("::set-output::\n::x"))

    def test_refuses_symbolic_link(self):
        self.write("a.md", "# A\n")
        blob = self.git("hash-object", "-w", "--stdin", input=b"../../secret").stdout.decode().strip()
        self.git("add", "a.md")
        self.git("update-index", "--add", "--cacheinfo", f"120000,{blob},lien.md")
        errors, _ = documents.check(self.root)
        self.assertEqual(len(errors), 1)
        self.assertIn("lien symbolique", errors[0])

    def test_refuses_an_empty_check(self):
        self.refused({"a.txt": "x\n"}, ("rien n'a été vérifié",))


class Attribution(Repository):
    """Chaque cas passe par le contrôle local et par celui du commit enregistré."""

    def setUp(self):
        super().setUp()
        self.shell = shutil.which("sh") or "sh"
        self.tree = self.git("write-tree").stdout.decode().strip()

    def result(self, number, name, email, message="docs: essai\n", committer=("Lina Martin", "lina@exemple.fr")):
        env = {**os.environ, "GIT_AUTHOR_NAME": name, "GIT_AUTHOR_EMAIL": email,
               "GIT_COMMITTER_NAME": committer[0], "GIT_COMMITTER_EMAIL": committer[1]}
        self.write(f"message{number}", message)
        local = subprocess.run([self.shell, str(HOOK), f"message{number}"], cwd=self.root, env=env, capture_output=True)
        sha = self.git("commit-tree", self.tree, "-F", f"message{number}", env=env).stdout.decode().strip()
        stored = subprocess.run([self.shell, str(HOOK), "--commit", sha], cwd=self.root, capture_output=True)
        return local.returncode, stored.returncode, stored.stderr.decode("utf-8", "replace")

    def results(self, cases):
        with ThreadPoolExecutor(6) as pool:
            return list(zip(cases, pool.map(lambda item: self.result(item[0], *item[1]), enumerate(cases))))

    def test_people(self):
        cases = [(name, "personne@exemple.fr") for name in ("Lina Martin", "Claude Martin", "Devin Durand", "Claude", "Devin")]
        cases.append(("Lina", "lina@exemple.fr", "docs: x\n\nCo-authored-by: Claude <c@exemple.fr>\n"))
        cases.append(("Claude", "c@exemple.fr", "docs: x\n", ("Claude", "c@exemple.fr")))
        for case, (local, stored, shown) in self.results(cases):
            with self.subTest(case=case):
                self.assertEqual((local, stored), (0, 0), shown)
                self.assertEqual("Prenom seul accepte" in shown, case[0] in ("Claude", "Devin") or len(case) == 3)
                self.assertNotIn("@", shown)

    def test_assistants(self):
        cases = [(name, "x@exemple.fr") for name in
                 ("Claude Code", "Claude Opus", "Claude Opus 5", "Devin AI", "claude[bot]",
                  "devin-ai-integration[bot]", "claude-code", "claude", "Claude AI", '"Claude Code"')]
        cases += [("Lina", "noreply@anthropic.com"), ("Claude", "noreply@anthropic.com"),
                  ("Claude", "claude@anthropic.com"), ("Devin", "bot@cognition.ai"), ("Claude", "sans-adresse"),
                  ("Lina", "12+claude[bot]@users.noreply.github.com")]
        cases += [("Lina", "lina@exemple.fr", f"docs: x\n\nCo-Authored-By: {author}\n") for author in
                  ("Claude <noreply@anthropic.com>", "Claude Code <x@exemple.fr>", "Claude <>", "Claude")]
        cases.append(("Lina", "lina@exemple.fr", "docs: x\n\n---\n\nCo-authored-by: Claude Code <x@exemple.fr>\n"))
        cases.append(("Lina", "lina@exemple.fr", "docs: x\n", ("Claude Code", "x@exemple.fr")))
        for case, (local, stored, shown) in self.results(cases):
            with self.subTest(case=case):
                self.assertEqual((local, stored), (1, 1), shown)


if __name__ == "__main__":
    unittest.main()
