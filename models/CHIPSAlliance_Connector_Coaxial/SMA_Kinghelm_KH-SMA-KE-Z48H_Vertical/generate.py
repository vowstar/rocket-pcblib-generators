# SPDX-License-Identifier: Apache-2.0
"""Kinghelm KH-SMA-KE-Z48H vertical jack. Dimensions in mm.

The 1/4-36 thread uses annular crests for assembly views. The insert,
contact bore and thread runouts are visual approximations.
"""
import Part

from electronic_parts import V, box, export, tube


def build(output):
    profile = [(0, 1.5), (3.1, 1.5), (3.1, 3.35), (2.75, 3.65)]
    for i in range(7):
        z = 3.65 + i * 25.4 / 36
        profile.extend([(2.75, z + .07), (3.175, z + .31),
                        (3.175, z + .40), (2.75, z + .64)])
    profile.extend([(2.75, 9.38), (2.68, 9.45), (0, 9.45)])
    wire = Part.makePolygon([V(r, 0, h) for r, h in profile + profile[:1]])
    barrel = Part.Face(wire).revolve(V(), V(0, 0, 1), 360)
    shell = box(0, 0, 0, 6.5, 6.5, 1.5).fuse(barrel)
    shell = shell.cut(tube(0, 0, -.1, 2.05, 10))
    insert = tube(0, 0, 0, 2.05, 7.52).cut(tube(0, 0, -.1, .64, 8))
    contact = tube(0, 0, -4.1, .45, 4.1).fuse(tube(0, 0, 0, .64, 7.46))
    contact = contact.cut(tube(0, 0, 4, .43, 4))
    items = [("Jack shell", "gold", shell), ("Insulator", "ptfe", insert),
             ("Centre socket", "gold", contact)]
    for x in (-2.54, 2.54):
        for y in (-2.54, 2.54):
            items.append((f"Ground {x} {y}", "gold", box(x, y, -4.1, .9, .9, 4.1)))
    export(output, __file__, items)
