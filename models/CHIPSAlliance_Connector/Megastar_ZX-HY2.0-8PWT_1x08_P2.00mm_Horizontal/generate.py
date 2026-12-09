# SPDX-License-Identifier: Apache-2.0
"""Megastar ZX-HY2.0-8PWT horizontal 8-pin 2.00 mm SMD header."""
from pathlib import Path
import tomllib

from model_builder import ModelBuilder


FRONT_Y = -5.40
BODY_WIDTH = 20.00
REAR_WIDTH = 18.50
CAVITY_WIDTH = 16.90
WINDOW_WIDTH = 13.00
BODY_HEIGHT = 5.20
STANDOFF = 0.10
PIN_PITCH = 2.00
PIN_COUNT = 8
EAR_X = 9.20


def build(output):
    builder = ModelBuilder()
    box, add = builder.box, builder.add
    materials = tomllib.loads(Path(__file__).with_name("model.toml").read_text())["materials"]
    lcp = tuple(materials["natural_lcp"]["srgb"])
    tin = tuple(materials["tin_plated_brass"]["srgb"])

    # Main 20.00 x 7.80 mm housing and stepped 18.50 mm rear support reaching 9.20 mm depth.
    front_block = box(-BODY_WIDTH / 2, FRONT_Y, STANDOFF,
                      BODY_WIDTH, 7.80, BODY_HEIGHT - STANDOFF)
    rear_step = box(-REAR_WIDTH / 2, FRONT_Y + 6.60, STANDOFF,
                    REAR_WIDTH, 2.60, 3.30)
    housing = front_block.fuse(rear_step).removeSplitter()

    # Mating cavity (6.60 mm deep) and top polarization window (E = 13.00 mm).
    cavity = box(-CAVITY_WIDTH / 2, FRONT_Y - 0.02, 0.70,
                 CAVITY_WIDTH, 6.62, 3.60)
    window = box(-WINDOW_WIDTH / 2, FRONT_Y - 0.02, 4.00,
                 WINDOW_WIDTH, 4.22, BODY_HEIGHT - 3.95)
    housing = housing.cut(cavity).cut(window)

    # Recessed side pockets for the two stamped SMT retention ears.
    for side in (-1, 1):
        cx = side * EAR_X
        pocket = box(cx - 0.50, -5.15, STANDOFF - 0.02, 1.00, 2.60, 2.60)
        housing = housing.cut(pocket)

    # Rear pin exit notches beneath the stepped back wall.
    for idx in range(PIN_COUNT):
        px = -7.00 + idx * PIN_PITCH
        slot = box(px - 0.30, 2.55, STANDOFF - 0.02, 0.60, 1.30, 2.25)
        housing = housing.cut(slot)

    add("Housing", housing.removeSplitter(), lcp)

    # Eight 0.50 mm square tin-plated brass contacts extending to Y = +5.10 mm (10.50 mm overall).
    for idx in range(PIN_COUNT):
        px = -7.00 + idx * PIN_PITCH
        blade = box(px - 0.25, FRONT_Y + 1.20, 1.75, 0.50, 7.30, 0.50)
        leg = box(px - 0.25, 2.60, 0.00, 0.50, 0.50, 2.25)
        foot = box(px - 0.25, 2.60, 0.00, 0.50, 2.50, 0.35)
        pin = blade.fuse([leg, foot]).removeSplitter()
        add(f"Pin_{idx + 1}", pin, tin)

    # Two side solder tabs seated at Z = 0, centered on X = +/-9.20 mm, Y = -3.85 mm.
    for label, side in (("L", -1), ("R", 1)):
        cx = side * EAR_X
        foot = box(cx - 0.40, -5.15, 0.00, 0.80, 2.60, 0.30)
        clip = box(cx - 0.15, -4.95, 0.00, 0.30, 2.20, 2.60)
        ear = foot.fuse(clip).removeSplitter()
        add(f"Mount_Tab_{label}", ear, tin)

    builder.export(output)
