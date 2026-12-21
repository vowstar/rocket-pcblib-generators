# SPDX-License-Identifier: Apache-2.0
"""LAILAN revision A. Pin one at the origin, simplified bends and keyway."""

from electronic_parts import box, export


def build(output):
    body = box(-3.81, -4.72, 0, 15.24, 4.9, 5)
    body = body.cut(box(-3.81, -5.38, 0.54, 14.12, 3.8, 3.92))
    body = body.cut(box(-3.81, -5.9, 4.4, 2.4, 2.8, 0.7))
    items = []
    for i in range(14):
        x, y = -1.27 * (i // 2), -1.27 * (i % 2)
        z = 3.135 if i % 2 == 0 else 1.865
        lead = box(x, y, -2.4, 0.4, 0.4, z + 2.6)
        span = 6.57 + y
        lead = lead.fuse(box(x, y - span / 2, z - 0.2, 0.4, span, 0.4))
        body = body.cut(lead)
        items.append((f"Pin {i + 1}", "gold", lead))
    export(output, __file__, [("Header", "black", body)] + items)
