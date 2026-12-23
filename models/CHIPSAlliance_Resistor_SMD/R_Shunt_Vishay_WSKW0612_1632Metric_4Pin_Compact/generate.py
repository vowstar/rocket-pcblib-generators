# SPDX-License-Identifier: Apache-2.0
"""Vishay WSKW0612, document 30332, page 2. All lengths in mm."""
from electronic_parts import box, export


def build(output):
    # Package top view. The sense pair faces +Y, on the pad 3/4 side.
    length, width, height = 1.50, 3.05, 0.457
    depth, sense, gap = 0.381, 0.51, 0.51
    current = width - sense - gap
    # External envelope only. Welds and internal foil are omitted. The
    # coating recess and colour approximate the construction drawing.
    parts = [("Coated element", "coating",
              box(0, 0, 0.01, length - 2 * depth, width, height - 0.01))]
    for side, index in ((-1, 1), (1, 2)):
        x = side * (length - depth) / 2
        parts.append((f"I{index} pad {index}", "tin",
                      box(x, (current - width) / 2, 0, depth, current, height)))
        parts.append((f"E{index} pad {index + 2}", "tin",
                      box(x, (width - sense) / 2, 0, depth, sense, height)))
    export(output, __file__, parts)
