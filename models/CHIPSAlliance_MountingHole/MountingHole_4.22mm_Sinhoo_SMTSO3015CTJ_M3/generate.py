# SPDX-License-Identifier: Apache-2.0
"""Sinhoo SMTSO3015CTJ, installed with the pick-up film removed."""
import FreeCAD as App
import Part

from electronic_parts import export


def build(output):
    v = App.Vector
    # Nominal drawing dimensions. The two bore leads and rim chamfers are visual.
    rz = [(2.78, 0), (2.78, 1.32), (2.60, 1.50), (1.55, 1.50),
          (1.23, 1.18), (1.23, -1.21), (1.55, -1.53), (1.865, -1.53),
          (2.045, -1.35), (2.045, 0)]
    profile = Part.makePolygon([v(r, 0, z) for r, z in rz + rz[:1]])
    body = Part.Face(profile).revolve(v(), v(0, 0, 1), 360)
    # Right-hand M3 x 0.5 thread, simplified root and crest truncation.
    path = Part.makeHelix(0.5, 4, 1.5)
    tooth = [(1.19, -0.20), (1.50, -0.026), (1.50, 0.026), (1.19, 0.20)]
    wire = Part.makePolygon([v(r, 0, z) for r, z in tooth + tooth[:1]])
    cut = Part.Wire(path.Edges).makePipeShell([wire], True, True)
    cut.translate(v(0, 0, -2))
    nut = body.cut(cut).removeSplitter()
    # Keep the four extrema of the flange on explicit STEP edges.
    ring = Part.makeCylinder(2.78, 1.32).cut(Part.makeCylinder(2.5, 1.32))
    nut = nut.cut(ring)
    for angle in (0, 90, 180, 270):
        section = Part.makeCylinder(2.78, 1.32, v(), v(0, 0, 1), 90)
        section = section.cut(Part.makeCylinder(2.5, 1.32))
        section.rotate(v(), v(0, 0, 1), angle)
        nut = nut.fuse(section)
    export(output, __file__, [("Tin-plated brass M3 standoff", "tin", nut)])
