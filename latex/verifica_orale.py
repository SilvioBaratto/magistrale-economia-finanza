#!/usr/bin/env python3
"""Controlli strutturali sulle tracce d'orale, prima di compilarle.

    python3 verifica_orale.py                                   # tutti i corsi
    python3 verifica_orale.py --corso legislazione-bancaria-1   # un corso
    python3 verifica_orale.py --quiet                           # solo i problemi

Le tracce stanno in esami/<corso>/src/, le bozze in esami/<corso>/.bozze/.

Due famiglie di controlli:

* FORMATO — quello che romperebbe pandoc/XeLaTeX o il filtro dei callout:
  front matter, una sola intestazione di capitolo, domande «## D<n> — ...»
  numerate in sequenza, ognuna con Domanda, Risposta da dare e
  Spiegazione (solo Domanda e Risposta per i corsi in SOLO_DOMANDA_RISPOSTA),
  callout con riga vuota prima e dopo, niente intestazioni di livello 3,
  wikilink, immagini o blocchi di codice.

* COMPLETEZZA — il confronto con la bozza in .bozze/. La revisione può solo
  aggiungere: se il file finale ha meno domande o meno righe della bozza,
  l'agente che l'ha riscritto si e' fermato a meta' ed e' stato troncato.
  E' il guasto piu' insidioso, perche' il file resta sintatticamente valido.

Per legislazione-bancaria-2 ci sono due controlli ulteriori, sulla cartella intera:

* SEDUTE — src/ deve coincidere con le sedute di
  .claude/skills/capire-legb-2/data/rami.yaml (un file per codice, nome col
  suo slug, da 1 a 8 domande).

* COPERTURA — esami/legislazione-bancaria-2/copertura.md assegna ogni
  argomento delle 12 note a una o più domande (o a un'esclusione motivata) e
  non deve contenere lacune aperte né id inesistenti. Se una nota è cambiata
  dopo l'audit lo segnala come avviso, senza fallire: va ricontrollata.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
# latex/ sits one level below the repository root, where the shared library lives. This module is
# also loaded in-process by the plugin, which has the library on the path already.
LIBRARY = str(REPO / "plugin" / "studio" / "lib")
if LIBRARY not in sys.path:
    sys.path.insert(0, LIBRARY)

from studiolib import piattaforma  # noqa: E402
from studiolib.impronte import impronta_coincide  # noqa: E402

ESAMI = Path(__file__).resolve().parent / "esami"
CORSI = ("legislazione-bancaria-1", "legislazione-bancaria-2")
CORSO_A_SEDUTE = "legislazione-bancaria-2"
RAMI_YAML = REPO / ".claude/skills/capire-legb-2/data/rami.yaml"
MAX_DOMANDE_PER_SEDUTA = 8
NOME_SEDUTA = "LEGB2_Orale_{codice}_{slug}.md"
# Two digits plus an optional lowercase letter: the letter marks a seduta added
# after the first numbering (07b sits between 07 and 08).
NOME_SEDUTA_RE = re.compile(r"^LEGB2_Orale_(\d\d[a-z]?)_.+\.md$")
NOTE_DIR = REPO / "obsidian/04-Legislazione-Bancaria-2"
COPERTURA = ESAMI / CORSO_A_SEDUTE / "copertura.md"
NOME_NOTA_RE = re.compile(r"^LEGB2 (\d\d) .+\.md$")
SEZIONE_NOTA_RE = re.compile(r"^##\s+Nota\s+(\d\d)\s+—\s+.*·\s+sha256\s+([0-9a-f]{64})\s*$")
ID_DOMANDA_RE = re.compile(r"\b\d\d[a-z]?-D\d+\b")
CELLE_RIGA_COPERTURA = 4
STATI_CON_DOMANDE = ("coperta", "parziale")
STATO_ESCLUSA = "esclusa"
STATO_LACUNA = "lacuna"
# Reasons an argument of a note may be left out of the oral volume; they mirror
# what the examiner does not ask (history, boilerplate, minor acts, textbook
# framing, FinTech, illustrative examples).
MOTIVI_ESCLUSIONE = ("storia", "contorno", "atto minore", "manuale", "FinTech", "esempio")
# Set per course by main(); controlla() reads the drafts from BOZZE.
SRC, BOZZE = Path(), Path()
CORSO = ""
# These courses keep only the question and the model answer: without the
# explanation the prose is far shorter than the drafts, so the line-count
# comparison below would flag every file as truncated.
SOLO_DOMANDA_RISPOSTA = {"legislazione-bancaria-1", "legislazione-bancaria-2"}

Q_RE = re.compile(r"^##\s+D(\d+)\s+—\s+(.+)$")
CALLOUT_RE = re.compile(r"^>\s*\[!(\w+)\]")
KINDS = {"question", "success", "info", "tip", "warning", "note", "abstract", "example"}


def frontmatter(lines: list[str]) -> tuple[dict, int]:
    if not lines or lines[0].strip() != "---":
        return {}, 0
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            meta = {}
            for line in lines[1:i]:
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip().strip('"').strip("'")
            return meta, i + 1
    return {}, 0


def controlla(path: Path) -> list[str]:
    testo = path.read_text(encoding="utf-8-sig")
    lines = testo.splitlines()
    problemi: list[str] = []

    meta, start = frontmatter(lines)
    if not meta:
        problemi.append("front matter YAML assente")
    else:
        for chiave in ("title", "subtitle"):
            if not meta.get(chiave):
                problemi.append(f"front matter: manca «{chiave}»")

    capitoli = [i for i, l in enumerate(lines) if l.startswith("# ")]
    if len(capitoli) != 1:
        problemi.append(f"attese 1 intestazione di capitolo, trovate {len(capitoli)}")

    # domande numerate in sequenza
    domande = [(i, Q_RE.match(l)) for i, l in enumerate(lines) if l.startswith("## ")]
    malformate = [i + 1 for i, m in domande if not m]
    if malformate:
        problemi.append(f"intestazioni ## non nella forma «## D<n> — titolo» alle righe {malformate[:5]}")
    numeri = [int(m.group(1)) for _, m in domande if m]
    if numeri and numeri != list(range(1, len(numeri) + 1)):
        atteso = [n for n, k in zip(numeri, range(1, len(numeri) + 1)) if n != k]
        problemi.append(f"numerazione delle domande non progressiva (prime anomalie: {atteso[:5]})")

    # sintassi che rompe la compilazione
    for i, l in enumerate(lines):
        if l.startswith("### "):
            problemi.append(f"intestazione di livello 3 alla riga {i + 1}")
            break
    if "[[" in testo:
        problemi.append("wikilink [[...]] presenti")
    if re.search(r"^!\[", testo, re.MULTILINE):
        problemi.append("immagini markdown presenti")
    if "```" in testo:
        problemi.append("blocchi di codice presenti")

    # callout: tipo noto, riga vuota prima, corpo non vuoto
    for i, l in enumerate(lines):
        m = CALLOUT_RE.match(l)
        if not m:
            continue
        if m.group(1).lower() not in KINDS:
            problemi.append(f"callout di tipo sconosciuto «{m.group(1)}» alla riga {i + 1}")
        if i > 0 and lines[i - 1].strip() != "":
            problemi.append(f"callout senza riga vuota prima, riga {i + 1}")
        if i + 1 >= len(lines) or not lines[i + 1].startswith(">"):
            problemi.append(f"callout senza corpo, riga {i + 1}")

    # ogni domanda ha i suoi tre blocchi: domanda, risposta da dare, spiegazione
    confini = [i for i, _ in domande] + [len(lines)]
    for k in range(len(confini) - 1):
        blocco = lines[confini[k]:confini[k + 1]]
        tipi = {CALLOUT_RE.match(l).group(1).lower() for l in blocco if CALLOUT_RE.match(l)}
        etichetta = lines[confini[k]].strip()
        if "question" not in tipi:
            problemi.append(f"«{etichetta}» senza callout [!question]")
        if "success" not in tipi:
            problemi.append(f"«{etichetta}» senza callout [!success]")
        if CORSO in SOLO_DOMANDA_RISPOSTA:
            if "info" in tipi:
                problemi.append(f"«{etichetta}» ha un callout [!info]: questo corso tiene solo Domanda e Risposta")
        elif "info" not in tipi:
            problemi.append(f"«{etichetta}» senza callout [!info] Spiegazione")

    # completezza rispetto alla bozza: la revisione puo' solo aggiungere
    bozza = BOZZE / path.name
    if bozza.exists():
        b_lines = bozza.read_text(encoding="utf-8-sig").splitlines()
        b_dom = len([l for l in b_lines if Q_RE.match(l)])
        if len(numeri) < b_dom:
            problemi.append(f"TRONCATO: {len(numeri)} domande contro le {b_dom} della bozza")
        elif CORSO not in SOLO_DOMANDA_RISPOSTA and len(lines) < len(b_lines) * 0.9:
            problemi.append(f"TRONCATO: {len(lines)} righe contro le {len(b_lines)} della bozza")
    elif CORSO not in SOLO_DOMANDA_RISPOSTA:
        # The drafts of the rewritten courses predate the new section names,
        # so a missing draft is expected there and not a sign of truncation.
        problemi.append("nessuna bozza di riferimento in .bozze/ (completezza non verificabile)")

    return problemi


def carica_rami(path: Path = RAMI_YAML) -> dict:
    """Load the branches and sedute of the LEGB-2 volume.

    Args:
        path: The `rami.yaml` file to parse.

    Returns:
        The parsed document, with the `rami` and `sedute` lists.
    """
    # Imported here so that the other courses run without PyYAML installed.
    import yaml

    return yaml.safe_load(path.read_text(encoding="utf-8-sig"))


def _problemi_numero_domande(path: Path) -> list[str]:
    """Report a seduta file with no questions or with more than the per-seduta cap."""
    righe = path.read_text(encoding="utf-8-sig").splitlines()
    numero = sum(1 for riga in righe if Q_RE.match(riga))
    if numero == 0:
        return [f"{path.name}: nessuna domanda"]
    if numero > MAX_DOMANDE_PER_SEDUTA:
        return [f"{path.name}: {numero} domande, il massimo per seduta è {MAX_DOMANDE_PER_SEDUTA}"]
    return []


def controlla_rami(src: Path, rami: dict) -> list[str]:
    """Check that the seduta files in `src` match the sedute listed in `rami`.

    Question numbering is not checked here: `controlla` already rejects gaps and
    duplicated `## D<n>` ids in each file.

    Args:
        src: Folder holding the `LEGB2_Orale_<codice>_<slug>.md` files.
        rami: Parsed `rami.yaml`; only the `codice` and `slug` of each entry of
            its `sedute` list are read.

    Returns:
        One message per problem, empty when the folder matches `rami`: a file
        with an unlisted code or a name outside the pattern, a file whose name
        differs from the expected one, a listed code without file, a seduta with
        no questions or with more than `MAX_DOMANDE_PER_SEDUTA`.
    """
    slug_per_codice = {seduta["codice"]: seduta["slug"] for seduta in rami["sedute"]}
    problemi: list[str] = []
    codici_presenti: set[str] = set()
    for path in sorted(src.glob("*.md")):
        corrisponde = NOME_SEDUTA_RE.match(path.name)
        if not corrisponde:
            forma = NOME_SEDUTA.format(codice="<codice>", slug="<slug>")
            problemi.append(f"{path.name}: nome non nella forma «{forma}»")
            continue
        codice = corrisponde.group(1)
        if codice not in slug_per_codice:
            problemi.append(f"{path.name}: il codice «{codice}» non è in rami.yaml")
            continue
        codici_presenti.add(codice)
        atteso = NOME_SEDUTA.format(codice=codice, slug=slug_per_codice[codice])
        if path.name != atteso:
            problemi.append(f"{path.name}: nome atteso «{atteso}», trovato «{path.name}»")
        problemi.extend(_problemi_numero_domande(path))
    for codice, slug in slug_per_codice.items():
        if codice not in codici_presenti:
            atteso = NOME_SEDUTA.format(codice=codice, slug=slug)
            problemi.append(f"seduta {codice}: manca il file {atteso} in src/")
    return problemi


def problemi_rami_del_corso() -> list[str]:
    """Return the `src/` versus `rami.yaml` problems of the course being checked.

    Courses that are not laid out in sedute have nothing to compare, so they
    get an empty list and `rami.yaml` is never read for them.
    """
    if CORSO != CORSO_A_SEDUTE:
        return []
    return controlla_rami(SRC, carica_rami())


def _id_domande_del_volume(src: Path) -> set[str]:
    """Return every question id (`<codice seduta>-D<n>`) found in the seduta files of `src`."""
    ids: set[str] = set()
    for path in src.glob("*.md"):
        corrisponde = NOME_SEDUTA_RE.match(path.name)
        if not corrisponde:
            continue
        for riga in path.read_text(encoding="utf-8-sig").splitlines():
            domanda = Q_RE.match(riga)
            if domanda:
                ids.add(f"{corrisponde.group(1)}-D{domanda.group(1)}")
    return ids


def _sezioni_copertura(testo: str) -> dict[str, tuple[str, list[list[str]]]]:
    """Split `copertura.md` into its `## Nota NN` sections.

    Args:
        testo: The whole file.

    Returns:
        For each note code, the SHA-256 recorded in the section header and the
        table rows whose first cell is a line number, each as its list of cells.
    """
    sezioni: dict[str, tuple[str, list[list[str]]]] = {}
    righe_correnti: list[list[str]] | None = None
    for riga in testo.splitlines():
        intestazione = SEZIONE_NOTA_RE.match(riga)
        if intestazione:
            righe_correnti = []
            sezioni[intestazione.group(1)] = (intestazione.group(2), righe_correnti)
        elif riga.startswith("##"):
            righe_correnti = None
        elif righe_correnti is not None and riga.startswith("|"):
            celle = [cella.strip() for cella in riga.strip().strip("|").split("|")]
            if celle[0].isdigit():
                righe_correnti.append(celle)
    return sezioni


def _problemi_riga_copertura(nota: str, celle: list[str], id_volume: set[str]) -> list[str]:
    """Check one row of the coverage table; return its problems, empty when the row is sound."""
    posizione = f"nota {nota} riga {celle[0]}"
    if len(celle) != CELLE_RIGA_COPERTURA:
        return [f"{posizione}: la riga ha {len(celle)} celle, ne servono {CELLE_RIGA_COPERTURA}"]
    _, argomento, cella_id, stato = celle
    if stato in STATI_CON_DOMANDE:
        ids = ID_DOMANDA_RE.findall(cella_id)
        if not ids:
            return [f"{posizione}: stato «{stato}» ma nessun id ({argomento})"]
        return [f"{posizione}: l'id {id_domanda} non esiste in src/" for id_domanda in ids if id_domanda not in id_volume]
    if stato.startswith(STATO_ESCLUSA):
        motivo = stato.partition(":")[2].strip()
        if motivo not in MOTIVI_ESCLUSIONE:
            return [f"{posizione}: esclusione senza uno dei motivi ammessi ({', '.join(MOTIVI_ESCLUSIONE)})"]
        return []
    if stato == STATO_LACUNA:
        return [f"{posizione}: lacuna aperta ({argomento})"]
    return [f"{posizione}: stato «{stato}» sconosciuto"]


def controlla_copertura(copertura: Path, src: Path, note_dir: Path) -> tuple[list[str], list[str]]:
    """Check that `copertura.md` covers every note of the dispensa and cites real questions.

    Args:
        copertura: The coverage file, one `## Nota NN — titolo · sha256 <hash>`
            section per note, each with rows `| riga | argomento | id | stato |`.
        src: Folder holding the seduta files, the source of the valid question ids.
        note_dir: Folder holding the `LEGB2 NN <titolo>.md` notes.

    Returns:
        A pair (problems, warnings). Problems: missing file, a note with no
        section, a malformed row, an unknown state, a covered row with no id or
        with an id that is not in `src`, an exclusion without a known reason, an
        open gap. Warnings: a note whose SHA-256 differs from the recorded one,
        so its rows must be checked again.
    """
    if not copertura.is_file():
        return [f"{copertura.name} assente"], []
    id_volume = _id_domande_del_volume(src)
    sezioni = _sezioni_copertura(copertura.read_text(encoding="utf-8-sig"))
    note = {corrispondenza.group(1): path for path in sorted(note_dir.glob("*.md")) if (corrispondenza := NOME_NOTA_RE.match(path.name))}
    problemi = [f"nota {codice}: manca la sezione in {copertura.name}" for codice in note if codice not in sezioni]
    for codice, (_, righe) in sezioni.items():
        for celle in righe:
            problemi.extend(_problemi_riga_copertura(codice, celle, id_volume))
    return problemi, _avvisi_note_cambiate(sezioni, note)


def _avvisi_note_cambiate(sezioni: dict[str, tuple[str, list[list[str]]]], note: dict[str, Path]) -> list[str]:
    """Warn for each note whose SHA-256 differs from the one recorded in its section."""
    return [
        f"nota {codice}: cambiata dopo l'audit di copertura, da ricontrollare"
        for codice, (digest, _) in sezioni.items()
        if codice in note and not impronta_coincide(note[codice], digest)
    ]


def problemi_copertura_del_corso() -> tuple[list[str], list[str]]:
    """Return the coverage problems and warnings of the course being checked.

    Only the LEGB-2 course has a `copertura.md`; the others get two empty lists.
    """
    if CORSO != CORSO_A_SEDUTE:
        return [], []
    return controlla_copertura(COPERTURA, SRC, NOTE_DIR)


def rinumera(path: Path) -> int:
    """Riporta le intestazioni «## D<n> — titolo» a una sequenza continua.

    Serve dopo che un agente ha aggiunto domande in coda: la numerazione e'
    l'unica cosa che un'aggiunta chirurgica non puo' sistemare da sola, e
    farla a mano e' il modo piu' rapido per introdurre un buco.
    """
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    n, cambi = 0, 0
    for i, l in enumerate(lines):
        m = Q_RE.match(l)
        if not m:
            continue
        n += 1
        if int(m.group(1)) != n:
            lines[i] = f"## D{n} — {m.group(2)}"
            cambi += 1
    if cambi:
        path.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return cambi


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--corso", action="append", choices=CORSI,
                    help="limita a un corso (ripetibile); di default tutti")
    ap.add_argument("--quiet", action="store_true", help="stampa solo i file con problemi")
    ap.add_argument("--rinumera", action="store_true",
                    help="riporta le domande a una numerazione continua prima di controllare")
    args = ap.parse_args()

    global SRC, BOZZE, CORSO
    guasti = 0
    for corso in args.corso or CORSI:
        CORSO = corso
        SRC, BOZZE = ESAMI / corso / "src", ESAMI / corso / ".bozze"
        print(f"== {corso}")
        guasti += verifica_corso(args)
    return 1 if guasti else 0


def verifica_corso(args: argparse.Namespace) -> int:
    """Check one course's tracks; return how many files have problems."""
    if args.rinumera:
        for p in sorted(SRC.glob("*.md")):
            cambi = rinumera(p)
            if cambi:
                print(f"  rinumerate {cambi} domande in {p.name}")

    files = sorted(SRC.glob("*.md"))
    if not files:
        print("nessuna traccia in src/")
        return 0

    guasti = 0
    for p in files:
        problemi = controlla(p)
        if problemi:
            guasti += 1
            print(f"✗ {p.name}")
            for x in problemi:
                print(f"    {x}")
        elif not args.quiet:
            print(f"✓ {p.name}")
    guasti_cartella = stampa_problemi_rami() + stampa_problemi_copertura()
    print(f"\n{len(files) - guasti}/{len(files)} tracce integre")
    return guasti + guasti_cartella


def stampa_problemi_rami() -> int:
    """Print the problems of the folder as a whole against `rami.yaml`; return 1 if there are any, else 0.

    They are not tied to one file, so they count as a single failure for the exit status and
    leave the per-file tally alone.
    """
    # rami.yaml lives in the capire-legb-2 skill, which the public export of this
    # folder does not carry: there the check is skipped instead of crashing.
    if CORSO == CORSO_A_SEDUTE and not RAMI_YAML.is_file():
        print(f"! {RAMI_YAML.name} non trovato: src/ non è confrontata con i rami")
        return 0
    problemi = problemi_rami_del_corso()
    if problemi:
        print("✗ src/ non coerente con rami.yaml")
        for problema in problemi:
            print(f"    {problema}")
    return 1 if problemi else 0


def stampa_problemi_copertura() -> int:
    """Print the coverage problems and warnings of the course; return 1 if there are problems, else 0.

    Warnings (a note changed after the audit) are shown but never fail the run.
    """
    problemi, avvisi = problemi_copertura_del_corso()
    if problemi:
        print("✗ copertura.md non coerente con le note e con il volume")
        for problema in problemi:
            print(f"    {problema}")
    for avviso in avvisi:
        print(f"! {avviso}")
    return 1 if problemi else 0


if __name__ == "__main__":
    # The marks ✓ and ✗ cannot be written to a Windows pipe that uses the console code page.
    piattaforma.usa_utf8_nei_flussi()
    raise SystemExit(main())
