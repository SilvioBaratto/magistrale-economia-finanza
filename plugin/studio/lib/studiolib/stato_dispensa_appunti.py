"""The dispensa stage of a course whose handout is written from its lecture notes (design §6.2).

The chapters are the ones the course file declares; a written chapter names its id in ``source: appunti:<id>``
and the notes it was built from in ``appunti:``. The stage is judged on those, never on the Moodle folders and
never on the date of the built PDF: building the PDF must not settle a chapter that did not take in its notes.
"""

from __future__ import annotations

from typing import Dict, List, Tuple

from . import lettura
from .capitoli import CapitoloAppunti, Raggruppamento, capitolo_citato, note_dichiarate, raggruppa_appunti
from .esiti import AVVISO, Esito
from .fonti_corso import FontiCorso, NotaVault
from .lettura import nome_composto
from .stato import (FASE_DISPENSA, FATTO, MANCANTE, SEPARATORE_ELENCO, SEPARATORE_PROBLEMI, STANTIO, Scansione,
                    Voce, elenca, voce_del_corso)
from .tempi import Orologio

MOTIVO_SENZA_CAPITOLI = "nessun capitolo: nessuna nota di {cartella} cita un capitolo dichiarato in «source: appunti:<id>»"
MOTIVO_SENZA_DICHIARAZIONE = ("nessun capitolo dichiarato: elenca i capitoli in [dispensa] capitoli del file del corso "
                              "({note} note da raggruppare)")
MOTIVO_MODELLI_SENZA_NOTE = ("nessun capitolo dichiarato ha note: i modelli di [dispensa] capitoli non corrispondono "
                             "a nessuna delle {note} note")
MOTIVO_LEZIONI_NON_TENUTE = "lezione non ancora tenuta: {identificativi}"


def fase_dispensa_appunti(fonti: FontiCorso, orologio: Orologio) -> Scansione:
    """Return the dispensa entry of a course whose handout comes from its lecture notes.

    ``mancante`` when no chapter of the vault cites ``source: appunti:<id>``: nothing is written yet. From then
    on the handout is ``stantio`` or ``fatto``, never ``mancante``, so a plan that rewrites it asks the gate
    first: ``stantio`` when a note is in no chapter or in two, a declared chapter that has notes is not written,
    a written chapter was built from other notes than the course file gives it, a note changed after its
    chapter, or a chapter cites an id the file does not declare (a renamed id lands here). A declared chapter
    with no note yet (a lecture not held) is only named in the motive.

    Args:
        fonti: The files of the course; its vault must exist.
        orologio: Clock that dates the notes and the chapters.

    Returns:
        The entry and the findings: one per note two chapters claim, plus those met while listing the notes.
        With chapters written and no ``appunti/`` folder on this machine there is no entry, only the finding:
        the chapters cannot be compared with notes that are not here.
    """
    gruppi = raggruppa_appunti(fonti.root, fonti.corso)
    scritti = _capitoli_scritti(fonti.vault.capitoli)
    avvisi = (*gruppi.avvisi, *_avvisi_dei_conflitti(fonti, gruppi))
    if not scritti:
        return Scansione((_voce(fonti, MANCANTE, _motivo_da_scrivere(fonti, gruppi)),), avvisi)
    if gruppi.cartella is None:
        return Scansione((), avvisi)
    problemi = [*_note_senza_capitolo(gruppi), *_note_in_conflitto(gruppi), *_capitoli_da_scrivere(gruppi, scritti),
                *_capitoli_con_note_diverse(gruppi, scritti), *_note_piu_recenti(gruppi, scritti, orologio),
                *_capitoli_non_dichiarati(gruppi, scritti)]
    lezioni = [MOTIVO_LEZIONI_NON_TENUTE.format(identificativi=elenca(gruppi.senza_note))] if gruppi.senza_note else []
    if problemi:
        return Scansione((_voce(fonti, STANTIO, SEPARATORE_PROBLEMI.join([*problemi, *lezioni])),), avvisi)
    raggruppate = sum(len(capitolo.note) for capitolo in gruppi.capitoli)
    riepilogo = f"capitoli: {len(scritti)}; note raggruppate: {raggruppate}"
    return Scansione((_voce(fonti, FATTO, SEPARATORE_PROBLEMI.join([riepilogo, *lezioni])),), avvisi)


def _voce(fonti: FontiCorso, stato: str, motivo: str) -> Voce:
    """Return the dispensa entry of the course with the given state and motive."""
    return voce_del_corso(fonti.corso, FASE_DISPENSA, stato, motivo)


def _motivo_da_scrivere(fonti: FontiCorso, gruppi: Raggruppamento) -> str:
    """Say why no chapter is written yet: none declared, none matching a note, or just not written."""
    note = sum(len(capitolo.note) for capitolo in gruppi.capitoli) + len(gruppi.senza_capitolo)
    if not gruppi.capitoli:
        return MOTIVO_SENZA_DICHIARAZIONE.format(note=note)
    if gruppi.senza_capitolo and not any(capitolo.note for capitolo in gruppi.capitoli):
        return MOTIVO_MODELLI_SENZA_NOTE.format(note=note)
    cartella = lettura.relativo(fonti.root, fonti.vault.cartella) if fonti.vault.cartella else ""
    return MOTIVO_SENZA_CAPITOLI.format(cartella=cartella)


def _capitoli_scritti(capitoli: Tuple[NotaVault, ...]) -> Dict[str, NotaVault]:
    """Return the written chapters that cite a chapter id, by id; the first note wins when two cite the same."""
    scritti: Dict[str, NotaVault] = {}
    for nota in capitoli:
        identificativo = capitolo_citato(nota.fonte)
        if identificativo is not None:
            scritti.setdefault(identificativo, nota)
    return scritti


def _avvisi_dei_conflitti(fonti: FontiCorso, gruppi: Raggruppamento) -> List[Esito]:
    """Return one finding for each note that two chapters of the course file claim."""
    return [Esito(AVVISO, lettura.relativo(fonti.root, nota),
                  f"{nota.stem}: rivendicata da più capitoli ({SEPARATORE_ELENCO.join(identificativi)})")
            for nota, identificativi in gruppi.in_conflitto]


def _note_senza_capitolo(gruppi: Raggruppamento) -> List[str]:
    """Return the sentence about lecture notes no chapter claims, empty when there are none."""
    nomi = [nota.stem for nota in gruppi.senza_capitolo]
    return [f"note senza capitolo ({len(nomi)}): {elenca(nomi)}"] if nomi else []


def _note_in_conflitto(gruppi: Raggruppamento) -> List[str]:
    """Return the sentence about notes two chapters claim, empty when there are none."""
    voci = [f"{nota.stem} ({SEPARATORE_ELENCO.join(identificativi)})" for nota, identificativi in gruppi.in_conflitto]
    return [f"note rivendicate da più capitoli ({len(voci)}): {elenca(voci)}"] if voci else []


def _capitoli_da_scrivere(gruppi: Raggruppamento, scritti: Dict[str, NotaVault]) -> List[str]:
    """Return the sentence about declared chapters that have notes and no written chapter."""
    mancanti = [capitolo.id for capitolo in gruppi.capitoli if capitolo.note and capitolo.id not in scritti]
    return [f"capitoli da scrivere ({len(mancanti)}): {elenca(mancanti)}"] if mancanti else []


def _note_del_capitolo(capitolo: CapitoloAppunti) -> Tuple[str, ...]:
    """Return the note names the course file gives ``capitolo``, in composed form and lecture order."""
    return tuple(nome_composto(nota.stem) for nota in capitolo.note)


def _capitoli_con_note_diverse(gruppi: Raggruppamento, scritti: Dict[str, NotaVault]) -> List[str]:
    """Return the sentence about written chapters built from other notes than the course file now gives them."""
    diversi = [capitolo.id for capitolo in gruppi.capitoli if capitolo.id in scritti
               and note_dichiarate(scritti[capitolo.id].appunti) != _note_del_capitolo(capitolo)]
    if not diversi:
        return []
    return [f"capitoli scritti da note diverse da quelle del file del corso ({len(diversi)}): {elenca(diversi)}"]


def _note_piu_recenti(gruppi: Raggruppamento, scritti: Dict[str, NotaVault], orologio: Orologio) -> List[str]:
    """Return the sentence about notes changed after the chapter built from them was written."""
    cambiate: List[str] = []
    for capitolo in gruppi.capitoli:
        scritto = scritti.get(capitolo.id)
        scritto_il = orologio.quando(scritto.percorso) if scritto is not None else None
        if scritto_il is None:
            continue
        cambiate.extend(nota.stem for nota in capitolo.note
                        if (nota_il := orologio.quando(nota)) is not None and nota_il.e_piu_recente_di(scritto_il))
    return [f"note cambiate dopo il loro capitolo ({len(cambiate)}): {elenca(cambiate)}"] if cambiate else []


def _capitoli_non_dichiarati(gruppi: Raggruppamento, scritti: Dict[str, NotaVault]) -> List[str]:
    """Return the sentence about written chapters that cite an id the course file does not declare."""
    dichiarati = {capitolo.id for capitolo in gruppi.capitoli}
    orfani = [identificativo for identificativo in scritti if identificativo not in dichiarati]
    return [f"capitoli che citano un id non dichiarato ({len(orfani)}): {elenca(orfani)}"] if orfani else []
