"""PFA 06, slide 4: ricavi e utili nel tempo lungo le cinque fasi del ciclo di vita dell'impresa."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
import style
from scipy.interpolate import UnivariateSpline

OUT = str(style.REPO / "obsidian/15-Politiche-Finanziarie-Aziendali/assets/pfa-06/fig01.png")

# The slide draws the two curves without a scale. Their shape is traced on the ink of the 1334 x 750 render
# of the slide, as (x, y) in pixels with y growing downward, one point every 12 to 24 px along x.
SLIDE_ORIGIN = (211, 409)
REVENUES_PX = (
    (213, 383.5), (224, 379.5), (236, 376.0), (248, 373.0), (260, 370.5), (272, 367.5), (284, 364.0),
    (296, 361.0), (308, 357.5), (320, 353.5), (335, 348.5), (344, 344.5), (356, 338.5), (368, 332.5),
    (380, 326.5), (392, 319.5), (400, 315.5), (424, 304.5), (448, 295.5), (472, 285.5), (496, 278.5),
    (520, 272.0), (544, 266.5), (568, 263.0), (592, 258.0), (616, 254.0), (640, 251.5), (664, 251.0),
    (688, 254.0), (712, 257.0), (736, 264.5), (760, 275.0), (784, 287.5), (808, 299.5), (822, 306.0),
)
EARNINGS_PX = (
    (213, 400.5), (224, 398.5), (236, 396.0), (248, 394.0), (260, 393.0), (272, 391.0), (284, 389.5),
    (296, 388.0), (308, 386.5), (320, 385.0), (335, 383.5), (344, 381.5), (356, 379.5), (368, 378.0),
    (380, 376.5), (392, 375.5), (400, 374.0), (424, 370.5), (448, 364.5), (472, 357.5), (496, 348.0),
    (520, 338.5), (544, 329.0), (568, 322.5), (592, 313.0), (616, 303.5), (640, 295.5), (664, 289.0),
    (688, 289.0), (712, 292.0), (736, 298.5), (760, 311.5), (784, 327.0), (808, 340.5),
)
# Vertical lines that separate the five stages, in slide pixels along x.
STAGE_EDGES_PX = (333, 443, 565, 700)
# The time axis of the slide stops at 845 px; the curves at 822 px.
TIME_AXIS_END_PX = 845

# Stage names as in the chapter text; "Crescita elevata" is broken in two lines so that it fits its band.
STAGE_NAMES = ("Avviamento", "Espansione", "Crescita\nelevata", "Maturità", "Declino")

# Drawing units are slide pixels from the origin; the room above the curves holds the stage labels
# and, on the right, the curve names.
X_MAX = 700
Y_MAX = 215
STAGE_LABEL_Y = 211
CURVE_NAME_GAP = 7
TIME_LABEL_END_GAP = 4
TIME_LABEL_RAISE = 6
ARROW_MARKER_SIZE = 5
CURVE_POINTS = 400
# Root-mean-square error of the tracing in pixels: the spline may move each point by about this much.
TRACE_NOISE_PX = 0.45
CURVE_LINE_WIDTH = 1.6
STAGE_LINE_WIDTH = 0.7
LABEL_SIZE = 9.5
LABEL_LINE_SPACING = 1.15
Y_AXIS_LABEL = "Ricavi e utili (\\$)"


def to_units(points_px):
    """Convert slide pixels into drawing units, with the origin at the axes and y growing upward."""
    origin_x, origin_y = SLIDE_ORIGIN
    return np.array([(x - origin_x, origin_y - y) for x, y in points_px], dtype=float)


def smooth_curve(points_px):
    """Return a dense (x, y) pair along the traced points, with the pixel noise of the tracing smoothed out."""
    points = to_units(points_px)
    x = np.linspace(points[0, 0], points[-1, 0], CURVE_POINTS)
    spline = UnivariateSpline(points[:, 0], points[:, 1], s=len(points) * TRACE_NOISE_PX**2)
    return x, spline(x)


def draw_stage_lines(ax):
    """Draw the vertical separators and write the number and name of each stage at the top of its band."""
    edges = [0.0] + [edge - SLIDE_ORIGIN[0] for edge in STAGE_EDGES_PX] + [TIME_AXIS_END_PX - SLIDE_ORIGIN[0]]
    for edge in edges[1:-1]:
        ax.plot([edge, edge], [0, Y_MAX], color=style.GREY, lw=STAGE_LINE_WIDTH)
    for number, (name, left, right) in enumerate(zip(STAGE_NAMES, edges[:-1], edges[1:]), start=1):
        ax.text((left + right) / 2, STAGE_LABEL_Y, f"Fase {number}\n{name}", ha="center", va="top",
                color=style.DARK, fontsize=LABEL_SIZE, linespacing=LABEL_LINE_SPACING)


def draw_curve_with_name(ax, points_px, name, color):
    """Draw a curve and write its name just past its last point."""
    x, y = smooth_curve(points_px)
    ax.plot(x, y, color=color, lw=CURVE_LINE_WIDTH)
    ax.text(x[-1] + CURVE_NAME_GAP, y[-1], name, ha="left", va="center", color=color, fontsize=LABEL_SIZE)


def draw_axes(ax):
    """Keep only the left and bottom axes, with an arrowhead on time, and name them."""
    ax.set_xlim(0, X_MAX)
    ax.set_ylim(0, Y_MAX)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_ylabel(Y_AXIS_LABEL)
    ax.plot(1, 0, ">", color=style.DARK, ms=ARROW_MARKER_SIZE, transform=ax.get_yaxis_transform(), clip_on=False)
    ax.text(X_MAX - TIME_LABEL_END_GAP, TIME_LABEL_RAISE, "Tempo", ha="right", va="bottom", color=style.DARK,
            fontsize=LABEL_SIZE)


def main():
    """Draw the figure and write its PNG and PDF."""
    fig, ax = style.figure()
    draw_axes(ax)
    draw_stage_lines(ax)
    draw_curve_with_name(ax, REVENUES_PX, "Ricavi", style.DARK)
    draw_curve_with_name(ax, EARNINGS_PX, "Utili", style.BLUE)
    style.save(fig, OUT)


if __name__ == "__main__":
    main()
