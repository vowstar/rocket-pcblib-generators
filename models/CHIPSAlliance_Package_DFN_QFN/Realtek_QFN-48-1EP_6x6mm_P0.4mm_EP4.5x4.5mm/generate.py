# SPDX-License-Identifier: Apache-2.0
"""Realtek section 11.1, nominal exposed metal 4.4 mm on a 4.5 mm land."""

from electronic_parts import leadless


def build(output):
    leadless(output, __file__, 6, 0.85, 0.2, 0.4, 0.4, 12, (4.4, 4.4), 4)
