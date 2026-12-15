# SPDX-License-Identifier: Apache-2.0
"""Ceramic 5 x 7 mm oscillators, in mm, viewed from above with pin 1 at upper left.

The package drawings define D, E, D1, E1, pitch, bottom contact dimensions,
pin 1 radius and side metallization. Recess depths, plating thickness, edge
radii, lid profile, index size and display colors are visual approximations.
The extra metallization on the two short sides stops above the seating plane.
"""

from FreeCAD import Vector
import Part

from model_builder import ModelBuilder


CERAMIC = (0.16, 0.14, 0.24)
GOLD = (0.92, 0.70, 0.33)
NICKEL = (0.81, 0.79, 0.76)
MARK = (0.21, 0.19, 0.19)

PLATING = 0.03
PITCH = 2.54


def rounded_layer(width, length, z, height, radius):
    base = ModelBuilder.box(-width / 2, -length / 2, z, width, length, height)
    return base.makeFillet(radius, [e for e in base.Edges if e.BoundBox.ZLength > 0])


def build_skyworks(output, *, height, body_height, main_length, main_setback,
                   end_length, end_width, end_setback, side_height, end_notch,
                   accent_pitch, accent_height):
    """Use a local outward +X axis to form each recessed, plated sidewall."""
    model = ModelBuilder()
    box = model.box
    body = rounded_layer(5, 7, PLATING, body_height - PLATING, 0.20)
    metals = []
    recesses = []

    def side(edge, angle, offset, width, bottom, top, foot=None):
        # Choose the cylinder radius from the mouth chord and sagitta.
        depth = 0.14
        radius = (depth**2 + (width / 2)**2) / (2 * depth)
        x = edge + radius - depth
        bore = Part.makeCylinder(radius, body_height + 0.1, Vector(x, 0, -0.05))
        slot = Part.makeCylinder(radius + PLATING, body_height + 0.1,
                                 Vector(x, 0, -0.05))
        mask = box(edge - 0.3, -0.5, bottom, 0.3, 1.0, top - bottom)
        metal = slot.common(mask).cut(bore)
        if foot is not None:
            bridge = box(edge - 0.2, -width / 2, 0, 0.2, width, PLATING)
            metal = metal.fuse(bridge).fuse(foot).cut(bore).removeSplitter()
        for shape in (slot, metal):
            shape.translate(Vector(0, offset, 0))
            shape.rotate(Vector(), Vector(0, 0, 1), angle)
        recesses.append(slot)
        return metal

    # Pins 1-6 have b = 1.40 and c = 0.60. Pin 1 has an inward semicircle.
    for pin, row in enumerate((PITCH, 0, -PITCH, -PITCH, 0, PITCH), 1):
        inner = 2.5 - main_setback - main_length
        if pin == 1:
            center = inner + 0.70
            stem = box(center, -0.70, 0, main_length - 0.70, 1.40, PLATING)
            arc = Part.makeCylinder(0.70, PLATING, Vector(center, 0, 0))
            foot = stem.fuse(arc.common(box(inner, -0.70, 0, 0.70, 1.40, PLATING)))
        else:
            foot = box(inner, -0.70, 0, main_length, 1.40, PLATING)
        angle, offset = (180, -row) if pin <= 3 else (0, row)
        metals.append(side(2.5, angle, offset, 0.60, 0, side_height, foot))

    # Only the Si570 has a central castellation at each short end.
    for sign in (1, -1):
        inner = 3.5 - end_setback - end_length
        foot = box(inner, -end_width / 2, 0, end_length, end_width, PLATING)
        if end_notch:
            foot = side(3.5, sign * 90, 0, end_notch, 0, side_height, foot)
        else:
            foot.rotate(Vector(), Vector(0, 0, 1), sign * 90)
        metals.append(foot)

    # Two isolated metal patches at each end, distinct from pins 7 and 8.
    patches = []
    for angle in (90, -90):
        for offset in (-accent_pitch / 2, accent_pitch / 2):
            z = (body_height - accent_height) / 2
            patches.append(side(3.5, angle, offset, 0.60, z, z + accent_height))

    model.add("Body", body.cut(Part.makeCompound(recesses)).removeSplitter(), CERAMIC)
    model.add("Seal", rounded_layer(4.80, 6.80, body_height, 0.06, 0.51), GOLD)
    lid_z = body_height + 0.06
    lid = rounded_layer(4.40, 6.20, lid_z, height - lid_z, 0.43)
    lid = lid.makeFillet(0.10, [e for e in lid.Edges if e.BoundBox.ZMin > height - 1e-6])
    spot = Part.makeCylinder(0.24, 0.01, Vector(-1.55, 2.48, height - 0.01))
    model.add("Cover", lid.cut(spot), NICKEL)
    model.add("Index", spot, MARK)
    for pin, metal in enumerate(metals, 1):
        model.add(f"Terminal{pin}", metal, GOLD)
    for index, patch in enumerate(patches, 1):
        model.add(f"SideMetal{index}", patch, GOLD)
    model.export(output)
    text = output.read_text().replace("HEADER;", "HEADER;\n/* SPDX-License-Identifier: Apache-2.0 */", 1)
    output.write_text("\n".join(line.rstrip() for line in text.splitlines()) + "\n")
