# SPDX-License-Identifier: Apache-2.0
"""TI DRL0008A, nominal plan and maximum height, in mm.

End terminations, edge bevels and the pin 1 index are simplified.
"""
from electronic_parts import box, export, tube


def build(output):
    body = box(0, 0, .025, 1.2, 2.1, .575)
    body = body.makeChamfer(.05, [e for e in body.Edges if e.BoundBox.ZMin > .59])
    index = tube(-.35, .77, .59, .085, .01)
    items = [("Pin 1 index", "dot", index)]
    for s in (-1, 1):
        for i in range(4):
            pin = i + 1 if s < 0 else 8 - i
            lead = box(s * .65, .75 - i * .5, 0, .3, .22, .13)
            body = body.cut(lead)
            items.append((f"Pin {pin}", "tin", lead))
    items.append(("Moulding", "black", body.cut(index)))
    export(output, __file__, items)
