"""Build or verify the two native, read-only agent registries (stdlib only)."""

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "docs/AGENT_CATALOG.md"
FORMATS = {
    ".claude/agents": "tools: Read, Grep, Glob",
    ".devin/agents": "allowed-tools:\n  - read\n  - grep\n  - glob",
}


def profiles():
    seen = set()
    for number, line in enumerate(CATALOG.read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith("|") or line.startswith(("| Profil |", "| --- |")):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) != 4 or not all(cells):
            raise ValueError(f"{CATALOG.name}:{number}: quatre cellules requises")
        match = re.fullmatch(r"`(ela-[a-z0-9]+(?:-[a-z0-9]+)*)`", cells[0])
        if not match or match[1] in seen:
            raise ValueError(f"{CATALOG.name}:{number}: profil invalide ou duplique")
        name, scope, question, result = match[1], *cells[1:]
        seen.add(name)
        for folder, tools in FORMATS.items():
            yield ROOT / folder / f"{name}.md", (
                f"---\nname: {name}\ndescription: {json.dumps(scope, ensure_ascii=False)}\n"
                f"{tools}\n---\n\n"
                f"Tu conseilles le projet Embedded Linux Academy sur ce domaine : {scope}.\n\n"
                f"Question à instruire : {question}\n\nLivrable : {result}\n\n"
                "Lis AGENTS.md, l'audit, la WBS et les passages utiles à la question confiée. "
                "Rends ton avis en français avec l'ID ou le niveau, les sources du dépôt "
                "et les vérifications restant à faire. Sépare faits, hypothèses et arbitrages.\n\n"
                "Lecture seule : propose, sans modifier de fichier, exécuter de commande, "
                "déléguer ni publier. Ne crée aucune identité Git ou GitHub et n'attribue "
                "aucune contribution à un assistant. La décision revient au mainteneur.\n\n"
                "<!-- Source : docs/AGENT_CATALOG.md ; génération : scripts/agents.py -->\n"
            )
    if not seen:
        raise ValueError(f"{CATALOG.name}: aucun profil")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify without writing")
    args = parser.parse_args()
    expected = dict(profiles())
    errors = []
    for path, content in expected.items():
        if path.is_file() and path.read_text(encoding="utf-8") == content:
            continue
        if args.check:
            errors.append(f"Absent ou different : {ascii(str(path.relative_to(ROOT)))}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content.encode("utf-8"))
    for folder in FORMATS:
        for path in sorted((ROOT / folder).glob("ela-*.md")):
            if path not in expected:
                errors.append(f"Profil sans entree catalogue : {ascii(str(path.relative_to(ROOT)))}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"{len(expected) // len(FORMATS)} profils, {len(expected)} definitions natives conformes.")


if __name__ == "__main__":
    main()
