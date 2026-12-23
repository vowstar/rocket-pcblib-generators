# SPDX-License-Identifier: Apache-2.0
"""TI DCK0006A, nominal plan and maximum height, in mm.

Approximate lead bends and mould taper. The index identifies pin 1.
"""
import Part

from electronic_parts import V, box, export, tube


def build(output):
    body = box(0, 0, .1, 1.25, 2, 1)
    body = body.makeChamfer(.065, [e for e in body.Edges if e.BoundBox.ZLength < .01])
    index = tube(-.34, .65, 1.09, .095, .01)
    items = [("Moulding", "black", body.cut(index)), ("Pin 1 index", "dot", index)]
    profile = [(.625, .53), (.81, .53), (.9, .15), (1.05, .15),
               (1.05, 0), (.78, 0), (.69, .38), (.625, .38)]
    for s in (-1, 1):
        for i in range(3):
            pin = i + 1 if s < 0 else 6 - i
            y = (1 - i) * .65
            wire = Part.makePolygon([V(s * x, y - .1125, z) for x, z in profile + profile[:1]])
            lead = Part.Face(wire).extrude(V(0, .225, 0))
            items.append((f"Pin {pin}", "tin", lead))
    export(output, __file__, items)
