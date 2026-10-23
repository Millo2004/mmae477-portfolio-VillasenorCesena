# Reflection — the whole frame in FEA

## Carried forward

- Arm design used in your frame (plate or tube) and material: Rectangular aluminum plate, 12.7 mm wide and 3.175 mm thick, using Aluminum 6061-T6 properties.
- P = T_hover, from `01` (gf, and N): 125.7 gf = 1.2327 N per motor.
- P_max = your motor's max thrust at full throttle, from `01` (gf, and N): 1,252 gf = 12.278 N per motor. Because the motor selected in Assignment 01 was different, this value was taken from published full-throttle testing of a comparable AMAXInno 2305 2350KV motor with a 5×4×3 propeller at approximately 16 V. It is an estimated load for the current Lumenier 2305 2400KV motor.
- E, from `04` (GPa): 68.9 GPa.
- I for your arm's cross-section (mm^4): 33.8730 mm⁴.

## Strength

- Strength value (MPa), and which kind (yield for aluminum, tensile for CF): 276 MPa, yield strength of Aluminum 6061-T6.
- Source (link or citation): https://www.matweb.com/search/datasheet.aspx?matguid=1b8c06d0ca7c456694c7777d9e10be5b&ckck=1
- Converted to gf/mm^2 (MPa x 101.97): 28,143.72 gf/mm².

## Checking the model (Step 1)

- Frame mass from your CAD model (g): 83.27 g.
- FEA software used: Autodesk Inventor 2026, Stress Analysis.
- Material assigned in the software (exact match, or closest substitute — say which): Aluminum 6061 from the Inventor material library, with Aluminum 6061-T6 properties used for the hand calculations and yield-strength comparison.
- How that compares to the 100 g assumed in `01`: The CAD frame is 16.73 g lighter than the original estimate, a reduction of 16.73%.
- If different: what W and T_hover would become with your actual frame mass: Assuming all other component masses remain unchanged, the total estimated drone mass decreases from 502.8 g to 486.07 g. The corresponding hover thrust decreases from 125.7 gf to 121.52 gf (1.1917 N) per motor. The original 125.7 gf was retained in the simulations for consistency with previous assignments.
- L_cad, arm length in your model, body to motor-mount center (mm): 72.5736 mm.
- y_hand_Lcad = P L_cad^3 / (3 E I) (mm): 0.06730 mm.

## Hover setup (Step 2)

- What region you fixed (which faces, roughly how big), and why that's a reasonable stand-in for a vehicle in flight: A fixed constraint was applied to the inside cylindrical surfaces of the four central mounting holes. This represents the restraint provided by the drone's central structure and attached components. It is a simplified approximation because the drone is not actually fixed in space during flight.
- How you applied the four loads (confirm: four separate Force loads): Four separate upward forces of 1.2327 N were applied perpendicular to the frame, one on each motor-mount surface. Gravity was disabled.
- Part or assembly? If assembly, what does the default "bonded" contact assume about your joints? The frame was modeled as a single solid part, so bonded assembly contacts were not required. The model does not account for flexibility or movement at the mounting bolts.

## Frame vs. beam (Steps 3–4)

- Where the maximum von Mises stress is, in words: The highest relevant stress occurs at the filleted inside corners where the arms connect to the central body plate. These locations experience stress concentrations because of the change in geometry.
- Arm tip deflection, probed at the motor mount (mm): 0.1316 mm.
- % difference from y_hand_Lcad: +95.55%. The frame's motor-mount deflection was approximately 1.96 times the hand-calculated cantilever deflection.
- Mid-length arm stress (von Mises for aluminum, 1st principal for CF) —FEA (MPa and gf/mm^2) vs. beam theory, M c / I with M = P L_cad / 2 (gf/mm^2): FEA = 2.095 MPa (213.63 gf/mm²). Beam theory = 2.0964 MPa (213.77 gf/mm²). The difference is approximately 0.065%, showing very close agreement at the arm's midpoint.
- Why does the frame deflect more (or not) than the `04` beam? What did `04`'s model assume about the root that this one doesn't? Assignment 04 assumed the arm was attached to a perfectly rigid wall, preventing all movement and rotation at the root. In the full-frame model, the arm is connected to a central plate that can also deform. This additional flexibility explains the larger tip displacement, even though the midpoint stress agrees closely with beam theory.

## Sharp vs. filleted corner (Step 5)

- How you refined the mesh (smaller Average Element Size, Local Mesh Control, or your software's equivalent): I used Inventor's Local Mesh Control to refine the arm-root regions while maintaining a global Average Element Size setting of 0.100. Local element sizes of 0.75 mm and 0.40 mm were used for the second and third refinements.
- Which stress you tracked (von Mises for aluminum, 1st principal for CF): Von Mises stress, since aluminum is a ductile material.
- Where the highest stress was in the sharp version, and in the filleted version: In both versions, the critical stress concentrations occurred around the arm-to-body transitions and their corners. Stresses at the constrained central mounting holes were excluded from the relevant stress comparison.
- Did max displacement settle as the mesh got finer, in both versions? Yes. Maximum displacement remained approximately 0.166 mm in both versions. The filleted results were 0.1660, 0.1657, and 0.1658 mm, while the sharp-corner results were 0.1659, 0.1664, and 0.1659 mm.
- Filleted version — did the highest stress settle? (values at each refinement, MPa): Yes. The stresses were 6.946 MPa at 5,605 elements, 6.715 MPa at 6,486 elements, and 6.933 MPa at 8,684 elements. The finest result differed from the first by only 0.19%, indicating that the stress was relatively stable with mesh refinement.
- Sharp version — did the highest stress settle, or keep climbing? (values at each refinement, MPa): The recorded relevant corner stresses increased from 4.563 MPa at 2,957 elements to 6.028 MPa at 3,256 elements and 6.821 MPa at 3,617 elements. This shows greater sensitivity to mesh refinement. However, the exact probe locations were not identical in every run. Comparable arm-root probes from the last two runs were 6.028 and 6.031 MPa, so those local values showed much better agreement than the changing peak values.
- Based on what you saw: which of these stress numbers would you trust for a design decision, and why? I would use the finest-mesh filleted result of 6.933 MPa for the design assessment. The 2 mm fillet represents a realistic rounded transition, and its peak stress remained relatively stable as the mesh was refined. The sharp-corner peak was more sensitive to mesh resolution and probe location, making it less reliable as a single design value.


## Full throttle and factor of safety (Step 6)

- Predicted peak stress at full throttle, by scaling hover (MPa): 69.054 MPa.
- Predicted tip deflection at full throttle, by scaling hover (mm): 1.310 mm at the motor-mount probe. The predicted global maximum displacement was 1.6514 mm.
- Simulated peak stress at full throttle (MPa): 69.06 MPa.
- Simulated tip deflection at full throttle (mm): 1.309 mm at the motor-mount probe. The global maximum displacement was 1.651 mm.
- Did prediction and simulation agree? If not, what was wrong? Yes. The predicted and simulated stress differed by approximately 0.008%, and the motor-mount displacement differed by approximately 0.06%. This close agreement is expected because the analysis assumes linear-elastic behavior and the force was increased without changing the geometry or constraints.
- Highest trustworthy stress at full throttle, and where it is (MPa, and gf/mm^2) — von Mises for aluminum, max principal (sigma_1) for CF: 69.06 MPa (7,042.16 gf/mm²), located at the lower-right arm-root fillet, away from the fixed mounting holes.
- FoS = strength / that stress: 276 / 69.06 = 4.00.
- If you checked the software's Safety Factor plot: its minimum, and what it divides by: The safety factor was calculated manually rather than taken from Inventor's Safety Factor plot. It uses the 6061-T6 yield strength divided by the maximum relevant von Mises stress. Inventor's safety-factor plot would need to use the same yield-strength property for an equivalent comparison.
- Does your frame clear FoS >= 1.5 at full throttle? Yes. The calculated factor of safety is 4.00, exceeding the required minimum of 1.5.
- Is full-throttle tip deflection more than ~10% of L_cad? No. The motor-mount deflection of 1.309 mm is approximately 1.80% of the 72.5736 mm arm length. Even the global maximum displacement of 1.651 mm is only 2.27% of the arm length.

## What you'd change

The current frame meets the mass and static strength requirements, so I would keep the 3.175 mm aluminum plate and the 2 mm arm-root fillets for now. The CAD frame is lighter than the original 100 g estimate, and the calculated factor of safety is approximately 4.00 at the estimated full-throttle load.

Before finalizing the design, I would investigate vibration and fatigue from the motors, impact loads from hard landings, and stress around the mounting holes. These conditions could create failure modes that the current static analysis does not capture.

## Anything still hard to pin down

The biggest uncertainty is the full-throttle motor thrust. Since my current motor differs from the one used in Assignment 01, I used published test data from a comparable 2305 motor instead of a measured value for my exact motor and propeller combination.

The fixed central mounting holes are also an idealization of the frame's support during flight. The simulation does not include gravity, motor and battery mass distributions, bolt flexibility, vibration, fatigue, or landing impacts. Local peak stresses are also affected by mesh resolution and probe location. Physical testing and additional load cases would be needed before treating the frame as fully validated.
