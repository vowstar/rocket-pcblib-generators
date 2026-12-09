# Megastar ZX-HY2.0-8PWT

FreeCAD model for C7429575 (8-pin 2.00 mm pitch horizontal SMD wire-to-board wafer). Dimensions are from the [Megastar outline drawing](https://www.lcsc.com/datasheet/C7429575.pdf).

- The mating axis is −Y, with the front opening face at Y = −5.40 mm and the board seating plane at Z = 0.
- The origin sits midway between the signal pad row (Y = +3.85 mm) and the side retention pad row (Y = −3.85 mm), matching the 10.90 mm manufacturer land pattern.
- Overall housing width is 20.00 mm (B), cavity width is 16.90 mm (D), top polarization cutout width is 13.00 mm (E), body depth is 9.20 mm, total depth with SMT pin tails is 10.50 mm, and height is 5.20 mm.
- Eight 0.50 mm square contacts are pitched at 2.00 mm (A = 14.00 mm) with pin 1 at X = −7.00 mm. Two side solder tabs sit at X = ±9.20 mm.

Internal latch barbs, small molding chamfers, and stamped tab reliefs are simplified for PCB assembly and enclosure clearance checks. Use a physical connector and mating plug for retention and tolerance-stack validation. The geometry contains no lettering or logos.

## Appearance

The [LCSC product listing](https://item.szlcsc.com/8427492.html) and manufacturer drawing specify a natural-color LCP housing and tin-plated brass contacts and solder tabs. STEP records the display sRGB colors; metallic and roughness values in `model.toml` describe the finish for physically based previews.
