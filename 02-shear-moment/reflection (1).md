# Reflection — shear force, bending moment, and self-weight

## What changed since your last pass (01)

Used the previous hover thrust of 125.7 gf and added the effect of arm self-weight on shear force and bending moment.


## Your numbers

- P = T_hover: 125.7 gf
- Arm length, L: 120 mm
- M(0), idealized: 15084 gf·mm

**Analysis 1 — flat plate**
- Material: Aluminum
- Part sourced: Online Metals 6061-T6511 Aluminum Rectangle Bar, 1/8" x 1/2"
- Link: https://www.onlinemetals.com/en/buy/aluminum/0-125-x-0-5-aluminum-rectangle-bar-6061-t6511-extruded/pid/20371
- Width x thickness: 12.7 mm x 3.175 mm
- Density: 2.70 g/cm³
- Area: 40.32 mm²
- w0: 0.10887 gf/mm
- Total arm self-weight: 13.06 gf
- M(0) with self-weight: 14300.14 gf·mm
- Change from idealized: -5.20%

**Analysis 2 — round tube**
- Material: Carbon fiber
- Part sourced: DragonPlate 10 mm OD x 0.288" ID Carbon Fiber Tube
- Link: https://dragonplate.com/dragonplate-carbon-tube-10mm-od-x-288id-x-24
- Outer diameter x wall thickness: 10 mm x ~1.34 mm
- Density: 1.55 g/cm³
- Area: 36.51 mm²
- w0: 0.05659 gf/mm
- Total arm self-weight: 6.79 gf
- M(0) with self-weight: 14676.55 gf·mm
- Change from idealized: -2.70%

## Comparing the two

The aluminum plate had the lower M(0) because its larger self-weight opposed more of the motor thrust. The difference is probably caused by both material density and geometry since both changed between the two designs. Self-weight has a noticeable but relatively small effect at this scale.

## Anything still hard to pin down


It is difficult to tell how much of the difference comes from material versus geometry without comparing the same shape in both materials.
