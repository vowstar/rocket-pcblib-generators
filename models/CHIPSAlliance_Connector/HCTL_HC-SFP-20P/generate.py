# SPDX-License-Identifier: Apache-2.0
"""HCTL revision A. Contact springs are shown in their unloaded position."""

from electronic_parts import box, export, tube


def build(output):
    # Card enters from -Y. Two pin rows staggered by 0.40 mm.
    body = box(0, 0, 0.1, 11, 7.8, 5.25).cut(box(0, -1.2, 3.18, 9.4, 5.6, 1.35))
    items = []
    for x in (-4.8, 4.8):
        items.append(("Locating post", "black", tube(x, 0, -0.9, 0.75, 1)))
    for i in range(10):
        for side in (-1, 1):
            x = -3.6 + 0.8 * i + 0.2 * side
            idx = i + 1 if side == 1 else 20 - i
            heel = box(x, -side * 4.06, 0, 0.36, 1.04, 0.2)
            riser = box(x, -side * 3.67, 0.2, 0.36, 0.2, 0.55)
            spring = box(x, -1.25, 3.18 if side == 1 else 4.4, 0.36, 4.9, 0.13)
            body = body.cut(heel).cut(riser)
            items.extend(
                [
                    (f"Tail {idx}", "tin", heel.fuse(riser)),
                    (f"Contact {idx}", "gold", spring),
                ]
            )
    export(output, __file__, [("LCP housing", "black", body)] + items)
