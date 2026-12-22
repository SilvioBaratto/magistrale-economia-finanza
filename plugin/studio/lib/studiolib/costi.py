"""Cost estimates of the stages of the pipeline: tokens and dollars before a step runs."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from statistics import median
from typing import Any, Dict, Mapping, Optional, Sequence

from .registro import CAMPO_DOLLARI, CAMPO_TOKEN, misure_della_fase
from .repo import RepoConfig, controlla_chiavi, leggi_toml

# costi.py sits in lib/studiolib/, and the table of costs next to the package, in lib/.
PERCORSO_COSTI = Path(__file__).resolve().parents[1] / "costi.toml"
DOVE_TABELLA_PASSATA = "tabella dei costi"
# Transcription is paid by the minute of audio and the build and export stages run scripts only, so
# none of the three has a row in the table of costs.
FASE_TRASCRIZIONE = "ingest"
FASI_SENZA_AGENTE = frozenset({"build", "export"})
CHIAVI_NUMERICHE = ("a", "b", "dollari_per_token")
CHIAVE_MISURATO = "misurato"
CHIAVI_COSTO = (*CHIAVI_NUMERICHE, CHIAVE_MISURATO)
# Three runs are the fewest that a median can tell from one odd run; only the latest five are read, so the
# estimate follows the prices and the habits of now and not those of the first runs of the stage.
MISURE_MINIME = 3
MISURE_RECENTI = 5


@dataclass(frozen=True)
class Stima:
    """What one step is expected to cost.

    Attributes:
        token: Model tokens; 0 for transcription and for a script.
        dollari: Cost in dollars.
    """

    token: int
    dollari: float


@dataclass(frozen=True)
class CostoFase:
    """The cost model of one stage that runs an agent: tokens = ``a`` + ``b`` * words.

    Attributes:
        a: Tokens a run costs whatever its size (briefs, tool calls, verification).
        b: Tokens added by each word of the input.
        dollari_per_token: Price of a token for this stage.
        misurato: ``True`` when ``a`` and ``b`` come from a measured run, ``False`` for a guess.
    """

    a: float
    b: float
    dollari_per_token: float
    misurato: bool


def carica_tabella(percorso: Optional[Path] = None) -> Dict[str, CostoFase]:
    """Read and validate the table of costs.

    Args:
        percorso: TOML file to read; ``costi.toml`` next to the package when omitted.

    Raises:
        FileNotFoundError: If the file is missing; the message names it.
        ValueError: If the file is not valid TOML or a stage is malformed; the message names the file
            and the stage.
    """
    file = PERCORSO_COSTI if percorso is None else percorso
    return convalida_tabella(leggi_toml(file), str(file))


def convalida_tabella(tabella: Mapping[str, Any], dove: str) -> Dict[str, CostoFase]:
    """Turn a parsed table of costs into one ``CostoFase`` per stage, rejecting what the schema does not know.

    Args:
        tabella: Stage name to its table, as ``tomllib`` returns it.
        dove: File or origin of the table, for the messages.

    Raises:
        ValueError: If a stage is not a table, has an unknown or missing key, a number that is not
            a number of at least zero (a boolean is not a number) or a ``misurato`` that is not a boolean.
    """
    costi: Dict[str, CostoFase] = {}
    for fase, valori in tabella.items():
        if not isinstance(valori, Mapping):
            raise ValueError(f"{dove}: «{fase}» deve essere una tabella")
        sede = f"{dove} [{fase}]"
        controlla_chiavi(valori, CHIAVI_COSTO, sede)
        mancanti = [chiave for chiave in CHIAVI_COSTO if chiave not in valori]
        if mancanti:
            raise ValueError(f"{sede}: mancano: {', '.join(mancanti)}")
        costi[fase] = _costo_fase(valori, sede)
    return costi


def stima(fase: str, *, parole: int = 0, minuti: float = 0.0, repo: RepoConfig,
          tabella: Optional[Mapping[str, Any]] = None,
          registro_voci: Sequence[Mapping[str, Any]] = ()) -> Stima:
    """Estimate the cost of one step.

    Args:
        fase: Stage name. ``ingest`` is transcription; ``build`` and ``export`` run no agent.
        parole: Words of the input the agent reads; it scales the agent stages.
        minuti: Minutes of audio to transcribe; it scales ``ingest``.
        repo: Repository configuration, whose ``prezzo_minuto`` prices transcription.
        tabella: Table of costs by stage, as ``tomllib`` returns it; ``costi.toml`` when omitted. It is
            validated like the file.
        registro_voci: Entries of the ledger in time order, as ``registro.leggi`` returns them; the costs
            that ``studio.py registra`` logged for the stage are read from them.

    Returns:
        Transcription costs ``minuti * repo.prezzo_minuto`` dollars and no tokens. An agent stage costs the
        median of its last ``MISURE_RECENTI`` logged runs when the ledger holds at least ``MISURE_MINIME``
        (the size of the input is not in the ledger, so the median does not scale with ``parole``); else
        ``round(a + b * parole)`` tokens at the price per token of the table.

    Raises:
        ValueError: If ``parole`` or ``minuti`` is negative, the table is malformed or the stage has no
            cost in it.
    """
    if parole < 0:
        raise ValueError("le parole non possono essere negative")
    if minuti < 0:
        raise ValueError("i minuti non possono essere negativi")
    if fase == FASE_TRASCRIZIONE:
        return Stima(token=0, dollari=minuti * repo.prezzo_minuto)
    if fase in FASI_SENZA_AGENTE:
        return Stima(token=0, dollari=0.0)
    misurata = _stima_misurata(fase, registro_voci)
    if misurata is not None:
        return misurata
    costi = carica_tabella() if tabella is None else convalida_tabella(tabella, DOVE_TABELLA_PASSATA)
    if fase not in costi:
        raise ValueError(f"nessun costo noto per la fase «{fase}» (fasi note: {', '.join(sorted(costi))})")
    costo = costi[fase]
    token = round(costo.a + costo.b * parole)
    return Stima(token=token, dollari=token * costo.dollari_per_token)


def _stima_misurata(fase: str, registro_voci: Sequence[Mapping[str, Any]]) -> Optional[Stima]:
    """Return the median of the last logged runs of ``fase``, or ``None`` when there are too few to trust."""
    recenti = misure_della_fase(registro_voci, fase)[-MISURE_RECENTI:]
    if len(recenti) < MISURE_MINIME:
        return None
    return Stima(token=round(median(misura[CAMPO_TOKEN] for misura in recenti)),
                 dollari=float(median(misura[CAMPO_DOLLARI] for misura in recenti)))


def _costo_fase(valori: Mapping[str, Any], sede: str) -> CostoFase:
    """Build the cost of one stage from its validated keys, checking the kind of each value."""
    for chiave in CHIAVI_NUMERICHE:
        numero = valori[chiave]
        if isinstance(numero, bool) or not isinstance(numero, (int, float)) or numero < 0:
            raise ValueError(f"{sede}: «{chiave}» deve essere un numero non negativo")
    if not isinstance(valori[CHIAVE_MISURATO], bool):
        raise ValueError(f"{sede}: «{CHIAVE_MISURATO}» deve essere vero o falso")
    a, b, dollari_per_token = (valori[chiave] for chiave in CHIAVI_NUMERICHE)
    return CostoFase(a=a, b=b, dollari_per_token=dollari_per_token, misurato=valori[CHIAVE_MISURATO])
