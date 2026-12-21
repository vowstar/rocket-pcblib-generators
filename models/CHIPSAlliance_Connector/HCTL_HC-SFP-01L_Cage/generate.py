# SPDX-License-Identifier: Apache-2.0
"""HCTL revision A. Formed fingers, latch and tail profiles are approximations."""

from electronic_parts import V, box, export, tube


def build(output):
    # Open rear floor accepts the separate host connector. Mouth faces -X.
    roof = box(-5.8, 0, 9.45, 48.7, 14.6, 0.25)
    for row in range(3):
        for col in range(4):
            roof = roof.cut(
                tube(
                    -18.55 + 9 * col + (4.5 if row != 1 else 0),
                    4 * (row - 1),
                    9.4,
                    0.85,
                    0.4,
                )
            )
    floor = box(-13.2, 0, 0, 33.9, 14.1, 0.25)
    floor = floor.cut(box(-27.6, 0, -0.1, 5.2, 4, 0.5))
    parts = [
        ("Ventilated cover", "steel", roof),
        ("Latch plate", "steel", floor),
        ("Rear", "steel", box(18.425, 0, 0, 0.25, 14.1, 9.45)),
    ]
    for side in (-1, 1):
        wall = box(-5.8, 7.175 * side, 0, 48.7, 0.25, 9.45)
        for z in (1.4, 3.5, 5.6, 7.7):
            wall = wall.cut(box(-27.3, 7.175 * side, z, 5.8, 0.5, 0.34))
        for x in (-11, -3, 6, 12):
            wall = wall.cut(box(x, 7.175 * side, 6.4, 1.5, 0.5, 1.1))
        parts.append(("Spring wall", "steel", wall))
    # XY positions measured from the mounting-hole pattern, CAD Y upwards.
    tails = [
        (-18.55, 7.12),
        (-8.55, 7.12),
        (1.45, 7.12),
        (4.25, 7.12),
        (8.95, 7.12),
        (11.45, 7.12),
        (13.95, 7.12),
        (18.55, 4.8),
        (18.55, -0.01),
        (18.55, -4.81),
        (16.45, -7.12),
        (13.95, -7.12),
        (8.95, -7.12),
        (6.45, -7.12),
        (4.25, -7.12),
        (-3.55, -7.12),
        (-13.55, -7.12),
        (-18.55, -1.46),
        (1.45, -3.96),
        (1.45, 1.45),
    ]
    for i, (x, y) in enumerate(tails, 1):
        w = 0.56 if i == 6 else 0.66
        a, b = (0.25, w) if i in (8, 9, 10, 18, 19, 20) else (w, 0.25)
        parts.append((f"Tail {i}", "tin", box(x, y, -3, a, b, 3)))
    # Register the land pattern and the model at solder tail 1.
    for _, _, shape in parts:
        shape.translate(V(18.55, -7.12, 0))
    export(output, __file__, parts)
