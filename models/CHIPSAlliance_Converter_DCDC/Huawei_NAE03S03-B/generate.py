# SPDX-License-Identifier: Apache-2.0
"""Huawei NAE03S03-B, manual v1.1 figures 6-2 and 6-3. Units in mm.

Top view, +Y up. Reflect the manufacturer's bottom view about X.
The corner dot indexes pad 2. Ground pad 1 has a matching chamfer.
Use nominal plan dimensions and maximum overall height. The mask pattern,
edge radii, plating, wrap depth and ink are visual approximations.
"""
import FreeCAD as App
import Part

from electronic_parts import box, export, tube


def terminals():
    # x measured from the centre of the substrate, not the inductor.
    outline = [(-.55, 0), (.55, 0), (.55, .57), (-.35, .57), (-.55, .37)]
    wire = Part.makePolygon([App.Vector(x, y, 0) for x, y in outline + outline[:1]])
    yield ("Pad 1 GND", "land", Part.Face(wire).extrude(App.Vector(0, 0, .015)))
    for y, row in ((1.17, (2, 13, 12, 11)), (-1.17, (5, 6, 7, 8))):
        for x, number in zip((-1.12, -.37, .38, 1.13), row):
            yield (f"Pad {number}", "land", box(x, y, 0, .40, .50, .015))
    for x, side in ((-1.145, (3, 4)), (1.145, (10, 9))):
        for y, number in zip((.37, -.38), side):
            yield (f"Pad {number}", "land", box(x, y, 0, .36, .40, .015))


def build(output):
    items = list(terminals())
    items.extend([
        ("Laminate", "edge", box(0, 0, .04, 2.8, 3.0, .21)),
        ("Bottom mask", "mask", box(0, 0, .015, 2.8, 3.0, .025)),
        ("Top mask", "mask", box(0, 0, .25, 2.8, 3.0, .04)),
    ])
    # Masked copper visible through the bottom coating, split into four bands.
    for i, (y, h) in enumerate(((1.16, .60), (.37, .78), (-.45, .64), (-1.16, .60))):
        band = box(0, y, .009, 2.69, h, .006)
        for _, _, land in items[:13]:
            band = band.cut(land)
        items.append((f"Bottom coating {i + 1}", "copper_mask", band))

    # Dark masked areas alongside the inductor and solder at each end.
    joints = {}
    for side in (-1, 1):
        for i, (y, length) in enumerate(((-.89, .89), (0, .78), (.89, .89))):
            area = box(side * 1.125, y, .29, .25, length, .006)
            if side == -1 and i == 2:
                area = area.cut(tube(-1.20, 1.15, .28, .14, .04))
            items.append((f"Top coating {side} {i}", "copper_mask", area))
        solder = box(0, side * 1.285, .29, 1.90, .17, .10)
        solder = solder.makeFillet(.042, solder.Edges)
        joints[side] = solder
        items.append((f"Solder {side}", "tin", solder))

    # Split one rounded envelope to keep the plated ends flush.
    shell = box(0, 0, .29, 2.0, 2.5, 1.31)
    shell = shell.makeFillet(.105, shell.Edges)
    for sign, name in ((1, "North"), (-1, "South")):
        wrap = box(0, sign * 1.11, .28, 2.1, .62, 1.34)
        items.append((f"{name} termination", "tin", shell.common(wrap).cut(joints[sign])))
        shell = shell.cut(wrap)
    items.append(("Inductor", "ferrite", shell))
    items.append(("Pad 2 index", "ink", tube(-1.20, 1.15, .29, .095, .012)))
    export(output, __file__, items)
