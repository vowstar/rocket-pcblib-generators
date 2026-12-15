# SPDX-License-Identifier: Apache-2.0
"""Si570 5 x 7 mm.

Skyworks Si570/571 Rev 1.6, Figure 8, Table 17. Use nominal dimensions
including H for all eight castellations. Use midpoints for c1 and p.
A max is 1.80 mm. The drawing does not dimension the contact setbacks,
short-side patch height or ceramic to lid split. See skyworks_builder.py.
"""
from skyworks_builder import build_skyworks


def build(output):
    build_skyworks(output, height=1.65, body_height=1.20,
                   main_length=1.27, main_setback=0.10,
                   end_length=1.17, end_width=1.00, end_setback=0.10,
                   side_height=0.65, end_notch=0.45,
                   accent_pitch=2.20, accent_height=0.70)
