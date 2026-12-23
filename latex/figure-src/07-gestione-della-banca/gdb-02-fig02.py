"""GDB 02, slide 10: scheme of a securitisation (Bruno, Figure 1.2).

Debtors, bank (originator), special purpose vehicle and investors, with the flows of assets (solid
arrows) and of payments (dashed arrows). Servicer, credit enhancement and rating agency appear in
the figure without arrows.
"""

import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import style
from modello_gdb02 import BOLD_WEIGHT, NORMAL_WEIGHT, FlowDiagram
from modello_schemi import Block, tint

OUT = str(style.REPO / "obsidian/07-Gestione-della-Banca/assets/gdb-02/fig02.png")

NODE_FILL_SHARE = 0.4
NODE_FILL = tint(style.GREY, NODE_FILL_SHARE)

DEBTORS_TEXT = (("Debitori", BOLD_WEIGHT),)
BANK_TEXT = (("Banca", BOLD_WEIGHT), ("(Originator)", NORMAL_WEIGHT))
SPV_TEXT = (("Cessionario", BOLD_WEIGHT), ("(SPV)", BOLD_WEIGHT))
INVESTORS_TEXT = (("Investitori", BOLD_WEIGHT),)
RATING_TEXT = (("Società\ndi rating", BOLD_WEIGHT),)
SERVICER_TEXT = (("Servicer", BOLD_WEIGHT),)
CREDIT_TEXT = (
    ("Credit enhancement", BOLD_WEIGHT),
    ("(fornito da banche, assicurazioni ecc.)", NORMAL_WEIGHT),
)
PAYMENTS_CAPTION = "versamenti in conto\ncapitale e interessi"
POOL_CAPTION = "cessione del pool"
CESSION_PRICE_CAPTION = "prezzo\ndi cessione"
ABS_CAPTION = "emissione/collocamento\ndi ABS"
SUBSCRIPTION_PRICE_CAPTION = "prezzo\ndi sottoscrizione"

HEIGHT = 2.85
MAIN_ROW_Y = 1.3
SPV_Y = 2.2
RATING_Y = 2.1
SUPPORT_Y = 0.3


@dataclass(frozen=True)
class Node:
    """A grey box, given by its centre and size, with the lines of text it holds."""

    cx: float
    cy: float
    w: float
    h: float
    lines: tuple

    @property
    def left(self):
        """Left edge."""
        return self.cx - self.w / 2

    @property
    def right(self):
        """Right edge."""
        return self.cx + self.w / 2

    @property
    def top(self):
        """Top edge."""
        return self.cy + self.h / 2


@dataclass(frozen=True)
class Flow:
    """An arrow with the italic caption that names it."""

    points: tuple
    dashed: bool
    caption: str
    caption_at: tuple


DEBTORS = Node(0.4, MAIN_ROW_Y, 0.72, 0.3, DEBTORS_TEXT)
BANK = Node(2.14, MAIN_ROW_Y, 0.82, 0.52, BANK_TEXT)
INVESTORS = Node(4.58, MAIN_ROW_Y, 0.8, 0.3, INVESTORS_TEXT)
SPV = Node(3.46, SPV_Y, 0.86, 0.52, SPV_TEXT)
RATING = Node(5.04, RATING_Y, 0.62, 0.52, RATING_TEXT)
SERVICER = Node(2.54, SUPPORT_Y, 0.72, 0.3, SERVICER_TEXT)
CREDIT = Node(4.2, SUPPORT_Y, 2.3, 0.45, CREDIT_TEXT)
NODES = [DEBTORS, BANK, INVESTORS, SPV, RATING, SERVICER, CREDIT]

# The two flows between bank and vehicle leave the top of the bank side by side, as on the slide.
POOL_STEM_X = 1.98
CESSION_PRICE_STEM_X = 2.3
POOL_ENTRY_Y = SPV_Y + 0.14
CESSION_PRICE_EXIT_Y = SPV_Y - 0.12
# The same pairing links the vehicle and the investors.
ABS_STEM_X = 4.64
SUBSCRIPTION_STEM_X = 4.4
PAYMENTS_CAPTION_Y = 0.97
RETURN_CAPTION_Y = 1.72
POOL_CAPTION_RISE = 0.12
ABS_CAPTION_RISE = 0.3

FLOWS = [
    Flow(
        ((DEBTORS.right, MAIN_ROW_Y), (BANK.left, MAIN_ROW_Y)),
        True,
        PAYMENTS_CAPTION,
        (1.15, PAYMENTS_CAPTION_Y),
    ),
    Flow(
        ((BANK.right, MAIN_ROW_Y), (INVESTORS.left, MAIN_ROW_Y)),
        True,
        PAYMENTS_CAPTION,
        (3.37, PAYMENTS_CAPTION_Y),
    ),
    Flow(
        (
            (POOL_STEM_X, BANK.top),
            (POOL_STEM_X, POOL_ENTRY_Y),
            (SPV.left, POOL_ENTRY_Y),
        ),
        False,
        POOL_CAPTION,
        (2.5, POOL_ENTRY_Y + POOL_CAPTION_RISE),
    ),
    Flow(
        (
            (SPV.left, CESSION_PRICE_EXIT_Y),
            (CESSION_PRICE_STEM_X, CESSION_PRICE_EXIT_Y),
            (CESSION_PRICE_STEM_X, BANK.top),
        ),
        True,
        CESSION_PRICE_CAPTION,
        (2.78, RETURN_CAPTION_Y),
    ),
    Flow(
        (
            (SPV.right, POOL_ENTRY_Y),
            (ABS_STEM_X, POOL_ENTRY_Y),
            (ABS_STEM_X, INVESTORS.top),
        ),
        False,
        ABS_CAPTION,
        (4.27, POOL_ENTRY_Y + ABS_CAPTION_RISE),
    ),
    Flow(
        (
            (SUBSCRIPTION_STEM_X, INVESTORS.top),
            (SUBSCRIPTION_STEM_X, CESSION_PRICE_EXIT_Y),
            (SPV.right, CESSION_PRICE_EXIT_Y),
        ),
        True,
        SUBSCRIPTION_PRICE_CAPTION,
        (3.85, RETURN_CAPTION_Y),
    ),
]

diagram = FlowDiagram(HEIGHT)


def draw_node(node):
    """Draw a grey box centred on the node, with its lines of text."""
    box = diagram.rect(
        node.left, node.cy - node.h / 2, node.w, node.h, face=NODE_FILL, edge=style.GREY
    )
    diagram.write(box, [Block(text, weight) for text, weight in node.lines])


def draw_flow(flow):
    """Draw the arrow of a flow, dashed or solid, and its caption."""
    arrow = diagram.dashed_arrow if flow.dashed else diagram.arrow
    arrow(list(flow.points))
    diagram.caption(*flow.caption_at, flow.caption)


for node in NODES:
    draw_node(node)
for flow in FLOWS:
    draw_flow(flow)
diagram.save(OUT)
