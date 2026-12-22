# SPDX-License-Identifier: Apache-2.0
"""Prosemi MLR06A1R005F2, two wide terminals on split Kelvin lands."""
import FreeCAD as App
import Part

from electronic_parts import box, export


def marking():
    """Approximate the top print without relying on installed fonts."""
    outlines = {
        "R": [(0, 0, .05, .56), (0, .51, .34, .05), (0, .26, .34, .05),
              (.29, .26, .05, .30), (.15, .12, .05, .17), (.19, .10, .12, .05),
              (.29, 0, .05, .14)],
        "0": [(0, 0, .05, .56), (0, .51, .34, .05), (0, 0, .34, .05),
              (.29, 0, .05, .56)],
        "5": [(0, .26, .05, .30), (0, .51, .34, .05), (0, .26, .34, .05),
              (.29, 0, .05, .30), (0, 0, .34, .05)],
    }
    for i, char in enumerate("R005"):
        strokes = [Part.makeBox(w, h, .005, App.Vector(i * .5 - .92 + x, y - .28, .345))
                   for x, y, w, h in outlines[char]]
        letter = strokes[0].multiFuse(strokes[1:]).removeSplitter()
        letter.rotate(App.Vector(), App.Vector(0, 0, 1), 90)
        yield (f"Print {i + 1}", "ink", letter)


def build(output):
    # Use the maximum body height. Coating thicknesses and printing are visual.
    items = [("Top coat", "coating", box(0, 0, .04, 1.6, 3.2, .305)),
             ("Underside", "mask", box(0, 0, .01, .8, 3.2, .03)),
             ("Pads 1 and 3", "tin", box(-.6, 0, 0, .4, 3.2, .04)),
             ("Pads 2 and 4", "tin", box(.6, 0, 0, .4, 3.2, .04))]
    export(output, __file__, items + list(marking()))
