# SPDX-License-Identifier: Apache-2.0
"""Hirose U.FL standard receptacle. Simplified insulator and shell slots."""

from electronic_parts import box, export, tube


def build(output):
    x = 0.475  # Connector centre relative to the land-pattern origin.
    outer = tube(x, 0, 0.38, 1, 0.87).cut(tube(x, 0, 0.36, 0.84, 1))
    outer = outer.cut(box(x, 0, 0.65, 2.1, 0.09, 0.7))
    insulator = box(x, 0, 0.10, 2.5, 1.88, 0.28).cut(box(x - 0.6, 0, 0, 1.8, 0.5, 0.18))
    insulator = insulator.cut(tube(x, 0, 0.18, 0.15, 0.2))
    items = [
        ("Shell", "gold", outer),
        ("Insulator", "ivory", insulator),
        (
            "Dielectric",
            "ivory",
            tube(x, 0, 0.38, 0.8, 0.18).cut(tube(x, 0, 0.37, 0.15, 0.2)),
        ),
        ("Contact", "gold", tube(x, 0, 0.18, 0.15, 0.96)),
        ("Feed", "gold", box(x - 0.75, 0, 0, 1.9, 0.5, 0.18)),
    ]
    for sign in (-1, 1):
        items.append(("Shield", "gold", box(x, sign * 1.28, 0, 1.9, 0.68, 0.38)))
    export(output, __file__, items)
