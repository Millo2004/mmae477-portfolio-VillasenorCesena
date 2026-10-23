# Reflection — beam deflection, hand calc vs. Inventor

## Carried forward from 02 and 03

- Plate width, b (mm): 12.7
- Plate thickness, h (mm):3.175
- Material (CF or aluminum): 6061 Aluminum
- P = T_hover (gf): 125.7
- I = b h^3 / 12 (mm^4), from `03`: 33.8730

## Young's modulus

- E, from a datasheet or reference (GPa): 68.9
- Source (link or citation): https://www.matweb.com/search/datasheet.aspx?matguid=1b8c06d0ca7c456694c7777d9e10be5b
- E converted to gf/mm^2 (E_GPa x 101,972): 7,025,870.8

## Hand calc

- EI (gf*mm^2): 237,987,322.5
- y_hand = P L^3 / (3 E I), L = 120 mm (mm): 0.30423

## Inventor model and simulation

- Material assigned in Inventor (exact match, or closest substitute — say
  which): Closest substitute - Aluminum 6061 (original was Aluminum 60616-T6)
- Constraint and load setup (brief description — confirms it matches the
  hand-calc assumptions): A 120 × 12.7 × 3.175 mm rectangular beam was modeled with a fixed constraint at the root (x = 0). A force of 1.2327 N was applied perpendicular to the beam at the free end (x = 120 mm), representing the motor's hover thrust.
- y_fea, maximum displacement (mm): 0.2981
- % difference between y_fea and y_hand: 0.2981
- If the % difference is large (over ~25%), what did you check, and what
  did you find? Not applicable. The difference was only 2.01%, showing good agreement between the hand calculation and FEA.

## Stress check: root vs. mid-span

- sigma_vM, root, top surface — hand value (from `03`) (gf/mm^2): 670.194
- sigma_vM, root, top surface — Inventor probe (gf/mm^2): 501.3963
- sigma_vM, mid-span (x = 60 mm), top surface — hand value (from `03`)
  (gf/mm^2): 344.281
- sigma_vM, mid-span, top surface — Inventor probe (gf/mm^2): 352.9251
- Which station's hand and FEA values agree more closely? Mid-span agreed more closely, with a difference of 2.51% compared to 25.19% at the root.
- Does this match the prediction you made in `03`'s "thinking ahead to
  FEA" section? If not, what do you think explains the difference? Yes. I predicted that mid-span would agree more closely because the fixed constraint at the root disturbs the local stress distribution. The FEA contour showed this nonuniform distribution near the root, while the mid-span stress agreed closely with beam theory.

## Anything still hard to pin down

The exact root stress remains somewhat uncertain because the fixed constraint creates a nonuniform stress distribution, making the FEA result sensitive to probe location and mesh resolution. Additionally, the hand stress values carried forward from Assignment 03 included self-weight effects, while this FEA simulation only considered the tip force.
