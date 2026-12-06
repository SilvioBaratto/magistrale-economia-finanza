#!/usr/bin/env python3
"""Sposta le domande del volume d'orale di LEGB-2 dalle 14 sezioni storiche alle sedute.

    python3 latex/migra_volume_legb2.py                 # prova su una cartella temporanea
    python3 latex/migra_volume_legb2.py --apply         # scrive i file nuovi in src/

Legge i vecchi file `LEGB2_Orale_NN_<slug>.md` (NN = 01-14), prende da `migrazione.yaml`
quali domande vanno in quale seduta e da `rami.yaml` titolo, ramo e punto della seduta.
Il testo delle domande non cambia: cambia solo il numero nell'intestazione `## Dn — titolo`.
Non cancella e non sovrascrive mai nulla: i vecchi file li toglie chi applica la migrazione.
"""
from __future__ import annotations

import argparse
import re
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
VOLUME_DIR = REPO_ROOT / "latex" / "esami" / "legislazione-bancaria-2"
DEFAULT_SRC = VOLUME_DIR / "src"
SPEC_PATH = VOLUME_DIR / "migrazione.yaml"
RAMI_PATH = REPO_ROOT / ".claude" / "skills" / "capire-legb-2" / "data" / "rami.yaml"

OLD_FILE_GLOB = "LEGB2_Orale_*.md"
OLD_FILE_RE = re.compile(r"^LEGB2_Orale_(\d\d)_")
OLD_SECTION_CODES = range(1, 15)
QUESTION_HEADING_RE = re.compile(r"^## D(\d+) — ([^\n]+)(?:\n|\Z)", re.MULTILINE)
LEVEL_TWO_HEADING_RE = re.compile(r"^## ", re.MULTILINE)

ID_MAP_FILENAME = "mappa-id.yaml"
ID_MAP_HEADER = (
    "# Generato da latex/migra_volume_legb2.py: id vecchio -> id nuovo. Non modificare a mano."
)
CROSS_CUTTING_POINTS_LABEL = "Punti 8-11"
NEWLINE = "\n"
ID_SEPARATOR = "-D"


def _format_id(section: str, number: int) -> str:
    """Build a question id such as `07-D4` from a section code and a question number."""
    return f"{section}{ID_SEPARATOR}{number}"


def _split_id(question_id: str) -> tuple[str, int]:
    """Split a question id such as `07-D4` into its section code and question number."""
    section, _, number = question_id.partition(ID_SEPARATOR)
    return section, int(number)


@dataclass(frozen=True)
class Block:
    """One question of the old volume, kept exactly as written."""

    old_id: str
    titolo: str
    corpo: str


def _read_exact(path: Path) -> str:
    # newline="" keeps CRLF and lone CR untouched: the question text must not change.
    with path.open(encoding="utf-8", newline="") as handle:
        return handle.read()


def _write_new(path: Path, content: str) -> None:
    # Mode "x" makes the no-overwrite rule hold even if the file appears after the check.
    with path.open("x", encoding="utf-8", newline="") as handle:
        handle.write(content)


def _load_yaml(path: Path) -> dict:
    return yaml.safe_load(_read_exact(path))


def _section_code(path: Path) -> str:
    match = OLD_FILE_RE.match(path.name)
    if match is None:
        raise ValueError(f"{path.name}: il nome non ha la forma LEGB2_Orale_NN_<slug>.md")
    return match.group(1)


def parse_blocks(path: Path) -> list[Block]:
    """Split one old track file into its questions without rewriting any text.

    The section code comes from the file name (`LEGB2_Orale_NN_...`). Whatever precedes the
    first question (front matter, chapter heading, introduction) is dropped.

    Args:
        path: An old `LEGB2_Orale_NN_<slug>.md` file.

    Returns:
        One block per `## Dn — titolo` heading, in file order. `corpo` is everything after
        the heading line up to the next question or the end of the file, newlines included.

    Raises:
        ValueError: If the file name has no section code, or a `## ` heading does not have
            the form `## Dn — titolo` (its text would silently end up in the previous body).
    """
    section = _section_code(path)
    text = _read_exact(path)
    headings = list(QUESTION_HEADING_RE.finditer(text))
    if len(headings) != len(LEVEL_TWO_HEADING_RE.findall(text)):
        raise ValueError(f"{path.name}: intestazioni ## non nella forma '## Dn — titolo'")
    blocks = []
    for index, heading in enumerate(headings):
        is_last = index + 1 == len(headings)
        end = len(text) if is_last else headings[index + 1].start()
        blocks.append(Block(
            old_id=_format_id(section, int(heading.group(1))),
            titolo=heading.group(2),
            corpo=text[heading.end():end],
        ))
    return blocks


def _check_spec(spec: dict, rami: dict, blocks: dict[str, Block]) -> None:
    known_codes = {seduta["codice"] for seduta in rami["sedute"]}
    cited: set[str] = set()
    for entry in spec["sedute"]:
        if entry["codice"] not in known_codes:
            raise ValueError(f"la seduta {entry['codice']} non è in rami.yaml")
        for old_id in entry["domande"]:
            if old_id not in blocks:
                raise ValueError(f"la specifica cita l'id vecchio {old_id}, che non esiste")
            if old_id in cited:
                raise ValueError(f"la specifica cita due volte l'id vecchio {old_id}")
            cited.add(old_id)
    unassigned = sorted(set(blocks) - cited)
    if unassigned:
        raise ValueError(f"id vecchi non assegnati a nessuna seduta: {', '.join(unassigned)}")


def _yaml_quoted(value: str) -> str:
    # Titles contain apostrophes and may contain double quotes; only `\` and `"` need escaping.
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _render_question(number: int, block: Block) -> str:
    # The last question of an old file ends with a single newline: trimming here and joining
    # with one blank line keeps a blank line before every heading wherever the question lands.
    return f"## D{number} — {block.titolo}\n{block.corpo.rstrip(NEWLINE)}"


def _render_seduta(seduta: dict, ramo_name: str, intro: str, questions: list[Block]) -> str:
    point_label = (
        CROSS_CUTTING_POINTS_LABEL if seduta["punto"] is None else f"Punto {seduta['punto']}"
    )
    subtitle = f"{point_label} del programma — Ramo {seduta['ramo']}: {ramo_name}"
    header = (
        f"---\ntitle: {_yaml_quoted(seduta['titolo'])}\n"
        f"subtitle: {_yaml_quoted(subtitle)}\n---\n\n"
        f"# {seduta['titolo']}\n\n{intro.strip()}\n\n"
    )
    sections = [_render_question(number, block) for number, block in enumerate(questions, start=1)]
    return header + "\n\n".join(sections) + "\n"


def build_files(
    spec: dict, rami: dict, blocks: dict[str, Block]
) -> tuple[dict[str, str], dict[str, str]]:
    """Lay the old questions out in the new sedute, producing the files in memory.

    Args:
        spec: Content of `migrazione.yaml`: per seduta its `codice`, the old ids in the new
            order (`domande`) and the introductory paragraph (`intro`).
        rami: Content of `rami.yaml`: the branches and, per seduta, slug, title, branch and point.
        blocks: The old questions keyed by old id.

    Returns:
        A pair `(files, id_map)`: file name -> full text, and old id -> new id (`SS-Dn`).

    Raises:
        ValueError: If the spec cites an old id that is not in `blocks` or cites one twice,
            leaves an old question unassigned, or names a seduta missing from `rami`. Nothing
            is produced in that case.
    """
    _check_spec(spec, rami, blocks)
    seduta_by_code = {seduta["codice"]: seduta for seduta in rami["sedute"]}
    ramo_name_by_id = {ramo["id"]: ramo["nome"] for ramo in rami["rami"]}
    files: dict[str, str] = {}
    id_map: dict[str, str] = {}
    for entry in spec["sedute"]:
        seduta = seduta_by_code[entry["codice"]]
        questions = [blocks[old_id] for old_id in entry["domande"]]
        name = f"LEGB2_Orale_{seduta['codice']}_{seduta['slug']}.md"
        files[name] = _render_seduta(
            seduta, ramo_name_by_id[seduta["ramo"]], entry["intro"], questions
        )
        for number, old_id in enumerate(entry["domande"], start=1):
            id_map[old_id] = _format_id(seduta["codice"], number)
    return files, id_map


def _read_old_volume(src: Path) -> dict[str, Block]:
    paths = sorted(src.glob(OLD_FILE_GLOB))
    if not paths:
        raise ValueError(f"nessun file {OLD_FILE_GLOB} in {src}")
    # Checked before parsing anything: a folder that already holds migrated files must be
    # reported for its codes above 14, not for the id clashes they would cause afterwards.
    migrated = [path.name for path in paths if int(_section_code(path)) not in OLD_SECTION_CODES]
    if migrated:
        raise ValueError(
            f"{', '.join(migrated)}: codice fuori da 01-14, la cartella non è il volume vecchio"
        )
    blocks: dict[str, Block] = {}
    for path in paths:
        for block in parse_blocks(path):
            if block.old_id in blocks:
                raise ValueError(f"{path.name}: l'id {block.old_id} compare due volte")
            blocks[block.old_id] = block
    return blocks


def _render_id_map(id_map: dict[str, str]) -> str:
    def numeric_order(old_id: str) -> tuple[int, int]:
        section, number = _split_id(old_id)
        return int(section), number

    rows = [f'"{old_id}": "{id_map[old_id]}"' for old_id in sorted(id_map, key=numeric_order)]
    return ID_MAP_HEADER + "\n" + "\n".join(rows) + "\n"


def migrate(src: Path, spec_path: Path, rami_path: Path, out: Path) -> dict[str, str]:
    """Write the new sedute files into `out` and the id map next to it.

    Everything is read and checked before the first file is written, and no existing file
    is ever overwritten or removed.

    Args:
        src: Folder holding the old `LEGB2_Orale_01..14_*.md` files.
        spec_path: Path of `migrazione.yaml`.
        rami_path: Path of `rami.yaml`.
        out: Folder receiving the new files; created if missing. `mappa-id.yaml` goes to
            its parent.

    Returns:
        The map of old id to new id.

    Raises:
        ValueError: If `src` is not the old volume (no files, a section code above 14, an
            unparsable file) or the spec does not match it.
        FileExistsError: If any file to be written already exists; it names the file.
    """
    blocks = _read_old_volume(src)
    files, id_map = build_files(_load_yaml(spec_path), _load_yaml(rami_path), blocks)
    id_map_path = out.parent / ID_MAP_FILENAME
    targets = [out / name for name in sorted(files)] + [id_map_path]
    for target in targets:
        if target.exists():
            raise FileExistsError(f"non sovrascrivo {target}")
    out.mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        _write_new(out / name, content)
    _write_new(id_map_path, _render_id_map(id_map))
    return id_map


def main(argv: list[str] | None = None) -> int:
    """Run the migration from the command line.

    Without `--apply` the migration runs in a temporary folder that is discarded, so the
    command only reports what it would produce. With `--apply` the new files are written into
    `--src` and `mappa-id.yaml` into its parent folder.

    Args:
        argv: Command-line arguments; `sys.argv[1:]` when omitted.

    Returns:
        0 on success, 1 when the migration is refused (the reason goes to stderr).
    """
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--src", type=Path, default=DEFAULT_SRC,
                        help="cartella con i vecchi file (default: src/ del volume LEGB-2)")
    parser.add_argument("--apply", action="store_true",
                        help="scrive i file nuovi in --src invece di provare in una cartella temporanea")
    args = parser.parse_args(argv)
    try:
        if args.apply:
            id_map = migrate(args.src, SPEC_PATH, RAMI_PATH, args.src)
        else:
            with tempfile.TemporaryDirectory() as scratch:
                id_map = migrate(args.src, SPEC_PATH, RAMI_PATH, Path(scratch) / "src")
    except (ValueError, FileExistsError) as error:
        print(f"errore: {error}", file=sys.stderr)
        return 1
    sedute_count = len({_split_id(new_id)[0] for new_id in id_map.values()})
    print(f"{len(id_map)} domande in {sedute_count} file")
    if args.apply:
        print(f"scritti in {args.src}; mappa in {args.src.parent / ID_MAP_FILENAME}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
