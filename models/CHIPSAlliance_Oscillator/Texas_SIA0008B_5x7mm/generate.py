# SPDX-License-Identifier: Apache-2.0
"""Generate the TI SIA0008B QFM-8 used by LMK61E2BAA-SIAR.

Drawing 4221443/B specifies the nominal plan, maximum overall height,
terminal sizes and placement. Pin 1 is upper left in the KiCad top view.
Layer thicknesses, finishes and the flush index inside the specified
pin 1 area are illustrative. No part-specific text or logo is applied.
"""
from pathlib import Path
import tomllib

from FreeCAD import Vector
import Part

from model_builder import ModelBuilder

WIDTH = 5.0
LENGTH = 7.0
HEIGHT = 1.15
SUBSTRATE_TOP = 0.22
TERMINAL_HEIGHT = 0.05
MASK_STANDOFF = 0.01
MARK_DEPTH = 0.01
CENTERS = (
    (-1.85, 2.54), (-1.85, 0), (-1.85, -2.54),
    (1.85, -2.54), (1.85, 0), (1.85, 2.54),
    (0, 2.865), (0, -2.865),
)


def build(output):
    model = ModelBuilder()
    materials = tomllib.loads(Path(__file__).with_name("model.toml").read_text())["materials"]
    colors = {name: tuple(finish["srgb"]) for name, finish in materials.items()}

    def layer(bottom, top):
        return model.box(-WIDTH / 2, -LENGTH / 2, bottom, WIDTH, LENGTH, top - bottom)

    mark = Part.makeCylinder(0.27, MARK_DEPTH, Vector(-1.68, 2.68, HEIGHT - MARK_DEPTH))
    body = layer(SUBSTRATE_TOP, HEIGHT).cut(mark)
    model.add("Body", body, colors["moulding"])
    model.add("Substrate", layer(TERMINAL_HEIGHT, SUBSTRATE_TOP), colors["substrate"])
    model.add("Index", mark, colors["mark"])

    terminals = []
    for pin, (cx, cy) in enumerate(CENTERS, start=1):
        w, h = (1.0, 1.4) if pin <= 6 else (0.8, 0.8)
        terminal = model.box(cx - w / 2, cy - h / 2, 0, w, h, TERMINAL_HEIGHT)
        terminals.append(terminal)
        model.add(f"Terminal{pin}", terminal, colors["terminals"])

    mask = layer(MASK_STANDOFF, TERMINAL_HEIGHT).cut(Part.makeCompound(terminals))
    model.add("Mask", mask, colors["mask"])
    model.export(output)
