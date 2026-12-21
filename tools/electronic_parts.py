# SPDX-License-Identifier: Apache-2.0
"""Millimetres, Z up, board surface at zero. Colour values are sRGB."""

import tomllib
from pathlib import Path

import FreeCAD as App
import ImportGui
import Part

V = App.Vector


def box(x, y, z, w, l, h):
    """Box centred in X/Y and standing on z."""
    return Part.makeBox(w, l, h, V(x - w / 2, y - l / 2, z))


def tube(x, y, z, radius, h):
    return Part.makeCylinder(radius, h, V(x, y, z))


def export(path, source, items):
    meta = tomllib.loads(Path(source).with_name("model.toml").read_text())
    doc = App.newDocument()
    try:
        objects = []
        for label, material, shape in items:
            if not shape.isValid() or not shape.Solids:
                raise ValueError(label)
            obj = doc.addObject("Part::Feature", "Component")
            obj.Label = label
            obj.Shape = shape
            obj.ViewObject.ShapeColor = tuple(meta["materials"][material]["srgb"])
            objects.append(obj)
        doc.recompute()
        ImportGui.export(objects, str(path))
        output = Path(path)
        text = output.read_text().replace(
            "HEADER;", "HEADER;\n/* SPDX-License-Identifier: Apache-2.0 */", 1
        )
        output.write_text("\n".join(line.rstrip() for line in text.splitlines()) + "\n")
    finally:
        App.closeDocument(doc.Name)


def leadless(path, source, size, height, width, length, pitch, count, ep, sides):
    """Top-view index at upper left. Terminal corners and underside dimples simplified."""
    body = box(0, 0, 0.02, size, size, height - 0.02)
    marker = tube(-size * 0.36, size * 0.36, height - 0.02, size * 0.044, 0.02)
    body = body.cut(marker)
    metal = 0.15 if sides == 2 else 0.2
    a, b = ep[0] / 2, ep[1] / 2
    chamfer = 0.25
    corners = [
        (-a, -b),
        (a, -b),
        (a, b),
        (-a + chamfer, b),
        (-a, b - chamfer),
        (-a, -b),
    ]
    pad = Part.Face(Part.makePolygon([V(x, y, 0) for x, y in corners])).extrude(
        V(0, 0, metal)
    )
    items = [("Exposed pad", "tin", pad), ("Index", "mark", marker)]
    body = body.cut(pad)
    for side in range(sides):
        for i in range(count):
            lead = box(
                (length - size) / 2,
                ((count - 1) / 2 - i) * pitch,
                0,
                length,
                width,
                metal,
            )
            lead.rotate(V(), V(0, 0, 1), side * 360 / sides)
            body = body.cut(lead)
            items.append((f"Pin {side * count + i + 1}", "tin", lead))
    export(path, source, [("Moulding", "black", body)] + items)
