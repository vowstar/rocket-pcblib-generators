# SPDX-License-Identifier: Apache-2.0
"""NKK A12AP in the maintained position towards terminal 1.
PCB top view. Terminal 1 is the origin. Mould features and tip are approximate.
"""
import Part
from electronic_parts import V, box, export, tube


def rounded(x, y, z, w, d, h, radius):
    solid = box(x, y, z, w, d, h)
    edges = [e for e in solid.Edges if e.BoundBox.ZLength > h - .01]
    return solid.makeFillet(radius, edges)


def build(output):
    cx, cy = 2.54, 1.0
    shell = rounded(cx, cy, .5, 9.0, 5.08, 8.1, .32)
    for sign in (-1, 1):
        shell = shell.fuse(box(cx + sign*4.6, cy, 1.25, .6, 2.6, 6.45))
        shell = shell.fuse(box(cx, cy + sign*2.68, 3.05, 1.5, .48, 2.6))
        for side in (-1, 1):
            shell = shell.fuse(box(cx + sign*4.15, cy + side*2.08, 0, .75, .74, .65))
    for x in (0, 2.54, 5.08):
        shell = shell.cut(tube(x, 0, .45, .3, .3))
    neck = rounded(cx, cy, 8.6, 6, 5, 4.5, .45)
    neck = neck.cut(box(cx + 2.9, cy, 8.55, .45, .65, 4.65))
    neck = neck.cut(rounded(cx, cy, 11.5, 4.5, 3.4, 1.9, 1.4))
    lever = tube(cx, cy, 11.75, 1.30, 10.05)
    lever = lever.fuse(Part.makeSphere(1.3, V(cx, cy, 21.8))).removeSplitter()
    lever.rotate(V(cx, cy, 13.1), V(0, 1, 0), -13)
    lever = lever.cut(box(cx, cy, 10, 6, 5, 1.5))
    items = [("Housing", "housing", shell.removeSplitter()),
             ("Slotted bushing", "housing", neck),
             ("Nickel lever", "nickel", lever)]
    for i in range(3):
        items.append((f"Terminal {i+1}", "gold", tube(2.54*i, 0, -3.1, .3, 3.85)))
    export(output, __file__, items)
