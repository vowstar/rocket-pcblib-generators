# SPDX-License-Identifier: Apache-2.0
"""Assembly envelope for LMK61E2BAA-SIAR.

SIA0008B mechanical drawing, 4221443/B.
See model.toml for the mechanical reference. KiCad top view has pin 1
at upper left. Seating plane Z=0. Body height uses the maximum dimension.
Contact thickness, lid seam, index spot and finishes are illustrative.
The main terminal centers use the package drawing, not the PCB lands.
"""
from model_builder import ModelBuilder
from FreeCAD import Vector
import Part

BODY = (0.1, 0.29, 0.19)
CAP = (0.34, 0.35, 0.37)
CONTACT = (0.89, 0.70, 0.30)
MARK = (0.08, 0.08, 0.08)
HEIGHT = 1.15


def build(output):
    model = ModelBuilder()
    box = model.box
    model.add("Body", box(-2.5, -3.5, 0.05, 5, 7, HEIGHT - 0.20), BODY)
    model.add("Cover", box(-2.25, -3.25, HEIGHT - 0.15, 4.5, 6.5, 0.14), CAP)
    spot = Part.makeCylinder(0.27, 0.01, Vector(-1.68, 2.68, HEIGHT - 0.01))
    model.add("Index", spot, MARK)
    for pin, (cx, cy) in enumerate((
        (-1.85, 2.54), (-1.85, 0), (-1.85, -2.54),
        (1.85, -2.54), (1.85, 0), (1.85, 2.54),
        (0, 2.865), (0, -2.865),
    ), start=1):
        w, h = (1, 1.4) if pin <= 6 else (0.8, 0.8)
        terminal = box(cx - w / 2, cy - h / 2, 0, w, h, 0.05)
        model.add(f"Terminal{pin}", terminal, CONTACT)
    model.export(output)
