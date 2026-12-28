"""Vérifier les liens internes, les identifiants et le texte du dépôt (OPS-001-F01).

Les fichiers lus sont des données : rien n'est exécuté ni modifié, aucune adresse externe
n'est ouverte. Python 3 et Git suffisent.
"""

import posixpath
import re
import subprocess
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
SPECS = "docs/02_FUNCTIONAL_SPECIFICATIONS/"
AUDIT = "docs/00_PROJECT_AUDIT.md"
SOURCES = {"docs/Cahier_de_charge.md", "docs/recommandation.md", "docs/autres_recommandations.md"}
MAX_BYTES = 1_000_000
MAX_LINE = 5_000  # au-delà, un texte piégé rendrait les recherches très lentes

TEST_ID = r"TEST-[A-Z0-9]+-\d{3}-\d{2,}"
DECISION_ID = r"DEC-\d{3}"
CITED = re.compile(rf"\b(?:{TEST_ID}|{DECISION_ID})\b")
LINK = re.compile(r"\]\(\s*(<[^>]*>|[^)\s]*)(?:\s+[\"'][^)]*)?\)")
REFERENCE = re.compile(r"^ {0,3}\[[^\]]+\]:\s*(\S+)")
FENCE = re.compile(r"^[\s>]*(?:(?:[-*+]|\d+[.)])\s+)?(`{3,}|~{3,})(.*)$")


def safe(text, limit=200):
    """Rendre un texte non fiable affichable, sans commande possible pour GitHub Actions."""
    text = "".join(c if c.isprintable() else "?" for c in str(text))[:limit]
    return text.replace("::", ": :").replace("##[", "## [")


def anchor(title):
    """Transformer un titre comme GitHub le fait pour son adresse."""
    title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", re.sub(r"<[^>]+>", "", title))
    kept = (c for c in title.strip().lower() if c.isalnum() or c in " -_" or unicodedata.category(c) == "Mn")
    return "".join(kept).replace(" ", "-")


def without_code_blocks(text):
    """Vider les blocs de code en gardant les numéros de ligne."""
    lines, opened = [], None
    for line in text.splitlines():
        found = FENCE.match(line)
        if opened:
            if found and found[1][0] == opened[0] and len(found[1]) >= len(opened) and not found[2].strip():
                opened = None
            line = ""
        elif found and "`" not in found[2]:
            opened, line = found[1], ""
        lines.append(line)
    return lines


def listed(root, *options):
    """Lister des fichiers avec Git."""
    output = subprocess.run(["git", "ls-files", "-z", *options], cwd=root, check=True, capture_output=True).stdout
    return [entry for entry in output.decode("utf-8", "surrogateescape").split("\0") if entry]


def tracked(root):
    """Lister les fichiers suivis par Git, avec leur type."""
    entries = (entry.split("\t", 1) for entry in listed(root, "-s"))
    return {path: meta.split()[0] for meta, path in entries}


def check(root):
    """Renvoyer la liste des erreurs et le nombre d'éléments lus."""
    root, errors = Path(root).resolve(), []
    files = tracked(root)
    untracked = set(listed(root, "--others", "--exclude-standard"))
    known, folders = set(files), {""}
    for path in files:
        while path := posixpath.dirname(path):
            folders.add(path)
    lowered = {path.lower(): path for path in known | folders}

    def error(path, line, message):
        place = f"{safe(path)}, ligne {line}" if line else safe(path)
        errors.append(safe(f"{place} : {message}", 1000))

    documents = {}
    for path, mode in sorted(files.items()):
        if not mode.startswith("100"):
            error(path, 0, "lien symbolique ou sous-module refusé. Ajoutez le fichier lui-même.")
            continue
        if re.search(r"[\\:]", path):
            error(path, 0, "nom de fichier refusé. N'employez ni « \\ » ni « : ».")
            continue
        full = root / path
        if not full.is_file() or full.is_symlink() or root not in full.resolve().parents:
            error(path, 0, "fichier suivi par Git mais absent du dossier. Restaurez-le ou retirez-le avec « git rm ».")
            continue
        with full.open("rb") as stream:
            data = stream.read(MAX_BYTES + 1)
        if b"\0" in data[:8192]:
            if path.lower().endswith(".md"):
                error(path, 0, "document illisible. Enregistrez-le en UTF-8.")
            continue
        if len(data) > MAX_BYTES:
            error(path, 0, "texte de plus de 1 Mo, non lu. Découpez-le.")
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            error(path, 0, "texte illisible. Enregistrez-le en UTF-8.")
            continue
        markdown = path.lower().endswith(".md")
        if markdown and any(len(line) > MAX_LINE for line in text.splitlines()):
            error(path, 0, f"une ligne dépasse {MAX_LINE} caractères, document non vérifié. Coupez-la.")
            continue
        for number, line in enumerate(text.splitlines(), 1):
            if line != line.rstrip() and path not in SOURCES:
                error(path, number, "espace en trop en fin de ligne. Supprimez-le.")
            if re.match(r"(<{7}|>{7})( |$)", line):
                error(path, number, "marque de conflit Git. Gardez la bonne version et supprimez les marques.")
        if markdown:
            documents[path] = without_code_blocks(text)

    anchors, defined, cited, links = {}, defaultdict(list), defaultdict(list), []
    for path, lines in documents.items():
        found, seen = set(), defaultdict(int)
        for number, line in enumerate(lines, 1):
            found.update(re.findall(r'<a\s+(?:id|name)="([^"]+)"', line))
            if title := re.match(r"^ {0,3}#{1,6}\s+(.*?)(?:\s+#+)?\s*$", line):
                name = anchor(title[1])
                found.add(f"{name}-{seen[name]}" if seen[name] else name)
                seen[name] += 1
            plain = re.sub(r"(`+)(?!`).+?(?<!`)\1(?!`)", " ", line)
            links += [(path, number, m[1].strip("<>")) for m in LINK.finditer(plain)]
            if reference := REFERENCE.match(plain):
                links.append((path, number, reference[1].strip("<>")))
            cells = [cell.strip() for cell in line.split("|")[1:]] if line.lstrip().startswith("|") else []
            if path.startswith(SPECS):
                for cell in cells:
                    if re.fullmatch(TEST_ID, cell):
                        defined[cell].append((path, number))
            if path == AUDIT and cells and re.fullmatch(DECISION_ID, cells[0]):
                defined[cells[0]].append((path, number))
            for match in CITED.finditer(line):
                cited[match[0]].append((path, number))
        anchors[path] = found

    count = 0
    for path, number, link in links:
        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:|//", link):
            continue
        count += 1
        target, _, part = link.partition("#")
        target, part = unquote(target), unquote(part)
        base = "" if target.startswith("/") else posixpath.dirname(path)
        goal = posixpath.normpath(posixpath.join(base, target.lstrip("/"))) if target else path
        goal = "" if goal == "." else goal
        # Un lien n'est jamais cherché sur le disque : sous Windows, « \\serveur » ouvrirait une adresse réseau.
        if goal == ".." or goal.startswith("../") or re.search(r"[\\:\0]", goal):
            error(path, number, f"le lien « {safe(link)} » sort du dépôt. Visez un fichier du projet.")
        elif goal not in known and goal not in folders:
            if goal.lower() in lowered:
                error(path, number, f"« {safe(link)} » : majuscules différentes. Écrivez « {safe(lowered[goal.lower()])} ».")
            elif goal in untracked or any(name.startswith(goal + "/") for name in untracked):
                error(path, number, f"« {safe(link)} » n'est pas encore suivi par Git. Lancez « git add » sur ce fichier.")
            else:
                error(path, number, f"« {safe(link)} » n'existe pas. Vérifiez le nom ou le dossier.")
        elif part and goal in anchors and part not in anchors[goal]:
            error(path, number, f"la partie « #{safe(part)} » n'existe pas dans {safe(goal)}. Vérifiez le titre visé.")

    for name, places in sorted(defined.items()):
        for path, number in places[1:]:
            first = places[0]
            error(path, number, f"{name} est déjà défini dans {safe(first[0])}, ligne {first[1]}. Prenez un nouveau numéro.")
    for name, places in sorted(cited.items()):
        if name not in defined:
            for path, number in places:
                error(path, number, f"{name} est cité mais n'est défini nulle part. Vérifiez le numéro.")

    if not documents:
        errors.append("Aucun document trouvé : rien n'a été vérifié.")
    return errors, f"{len(files)} fichiers, {len(documents)} documents, {count} liens internes, {len(defined)} identifiants"


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    errors, summary = check(ROOT)
    for message in errors:
        print(f"- {message}")
    print(f"{summary} lus. {len(errors)} erreur(s)." if errors else f"{summary} lus. Aucune erreur.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
