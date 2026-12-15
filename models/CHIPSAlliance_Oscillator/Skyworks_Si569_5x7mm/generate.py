# SPDX-License-Identifier: Apache-2.0
"""Si569 5 x 7 mm, including 569AAAA002024ABG.

Skyworks 206626A, Figure 6.1, Table 6.1. Use nominal dimensions including
A3 for the six castellations, A2 for the short-side metal and L3 for the
two end contact setbacks. Use the midpoint for p. A max is 1.33 mm.
The ceramic to lid height split is approximate. See skyworks_builder.py.
"""
from skyworks_builder import build_skyworks


def build(output):
    build_skyworks(output, height=1.18, body_height=0.85,
                   main_length=1.17, main_setback=0.10,
                   end_length=1.10, end_width=0.60, end_setback=0.20,
                   side_height=0.55, end_notch=None,
                   accent_pitch=1.80, accent_height=0.50)
