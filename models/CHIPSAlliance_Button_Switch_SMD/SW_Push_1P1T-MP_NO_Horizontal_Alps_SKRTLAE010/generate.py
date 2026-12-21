# SPDX-License-Identifier: Apache-2.0
"""Generate the ALPS Alpine SKRTLAE010 side-push tactile switch."""
import FreeCAD as App
import Part

from electronic_parts import export


def build(output):
    items = []

    def block(x, y, z, width, depth, height):
        return Part.makeBox(width, depth, height, App.Vector(x, y, z))

    def add(name, shape, material):
        if len(shape.Solids) != 1:
            raise ValueError(name)
        # The footprint origin is 0.15 mm behind the locating tabs.
        shape = shape.copy()
        shape.translate(App.Vector(0, -0.15, 0))
        items.append((name, material, shape))

    def front(radius, y, length, x=0, z=1.70):
        return Part.makeCylinder(radius, length, App.Vector(x, y, z), App.Vector(0, 1, 0))

    def guide(x):
        # Drawing 1 shows stamped tabs, 0.70 wide in side view.
        profile = [(-0.35, 0.25), (-0.35, -0.26), (-0.16, -0.45),
                   (0.16, -0.45), (0.35, -0.26), (0.35, 0.25)]
        points = [App.Vector(x, y, z) for y, z in profile]
        return Part.Face(Part.makePolygon(points + points[:1])).extrude(App.Vector(0.20, 0, 0))

    plate = block(-2.25, -1.21, 0, 4.50, 0.175, 3.30)
    cheeks = [block(x, -1.21, 0.20, 0.20, 2.46, 2.25) for x in (-2.225, 2.025)]
    feet = [block(x, -1.30, 0, 0.80, 0.50, 0.15) for x in (-2.25, 1.45)]
    tabs = [guide(x) for x in (-2.225, 2.025)]
    studs = [front(0.31, -1.30, 0.30, x, 2.76) for x in (-1.56, 1.56)]
    notches = [block(x, -1.25, 0, 0.34, 0.30, 0.64) for x in (-1.55, 1.21)]
    rim = plate.fuse(cheeks + feet + tabs)
    clip = rim.cut(studs + notches + [front(1.14, -1.25, 0.30)]).removeSplitter()
    add("Faceplate", clip, "faceplate")

    body = block(-2.025, -1.035, 0.12, 4.05, 2.385, 3.18)
    back = block(-0.77, 1.35, 0.60, 1.54, 0.20, 2.70)
    windows = [block(x, -0.05, 3.02, 0.81, 1.45, 0.36) for x in (-1.77, 0.96)]
    contacts = [block(x, 0.015, 3.02, 0.61, 0.58, 0.19) for x in (-1.67, 1.06)]
    housing = body.fuse(studs + [back]).cut(windows + [clip]).removeSplitter()
    add("Housing", housing, "housing")
    for index, contact in enumerate(contacts, 1):
        add(f"Contact_{index}", contact, "contacts")

    cap = front(1.0, -2.05, 1.015)
    cap = cap.makeFillet(0.09, [e for e in cap.Edges if e.BoundBox.YMax < -2.04])
    add("Actuator", cap, "actuator")
    for index, (x, width) in enumerate(((-1.50, 0.65), (-0.25, 0.50), (0.85, 0.65)), 1):
        foot = block(x, 0.37, 0, width, 1.23, 0.12)
        bend = block(x, 1.35, 0.12, width, 0.25, 0.41)
        terminal = foot.fuse(bend).removeSplitter()
        add(f"Terminal_{index}", terminal, "terminals")

    export(output, __file__, items)
