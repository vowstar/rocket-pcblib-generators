# SPDX-License-Identifier: Apache-2.0
"""CONNFLY DS1023-2x12SF11. Pad 1 at the origin, pad 2 on +Y.

The tails span 2.56 mm per the drawing. The lead-ins and spring profiles
are simplified. All dimensions are in mm.
"""
import Part

from electronic_parts import V, box, export


def entrance(x, y):
    sections = []
    for z, r in ((1, .5), (8.12, .5), (8.5, .83), (8.6, .83)):
        sections.append(Part.makePolygon([V(x + u, y + v, z) for u, v in
                                          [(-r, -r), (r, -r), (r, r), (-r, r), (-r, -r)]]))
    return Part.makeLoft(sections, True, True)


def build(output):
    housing = box(13.97, 1.27, 0, 30.98, 5, 8.5)
    cavities, items = [], []
    for pin in range(24):
        x, y = 2.54 * (pin // 2), 2.54 * (pin % 2)
        cavities.append(entrance(x, y))
        tail = box(x, y + (.01 if y else -.01), -3, .60, .40, 4)
        base = box(x, y, 1, .9, .44, 1)
        spring = base.fuse(tail)
        for side in (-1, 1):
            spring = spring.fuse(box(x + side * .37, y, 2, .16, .44, 5.4))
        cavities.append(tail)
        items.append((f"Contact {pin + 1}", "gold", spring.removeSplitter()))
    items.append(("Housing", "black", housing.cut(tuple(cavities))))
    export(output, __file__, items)
