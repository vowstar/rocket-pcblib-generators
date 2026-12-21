# SPDX-License-Identifier: Apache-2.0
"""TI DSG0008A, nominal values. Index chamfer follows drawing 4218900."""

from electronic_parts import leadless


def build(output):
    leadless(output, __file__, 2, 0.75, 0.25, 0.3, 0.5, 4, (0.9, 1.6), 2)
