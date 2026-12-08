# Reflection — 3D forces and moments on a quadcopter arm

**Name:** Emilio Villasenor

## Reference inputs

The prescribed model uses a solid, rectangular cantilever with **L = 120 mm**, **b = 20 mm**, **h = 10 mm**, **E = 3.0 GPa**, and **ν = 0.35**. Loads are +250 gf for the transverse-force cases, +3750 gf·mm for the motor reaction moment, and +2000 gf·mm for the torsion case. The mesh uses 16 × 4 × 4 divisions with quadratic tetrahedral elements. These are the lab's common reference parameters, **not** the unfinished 7-inch frame geometry.

## Step 1 — Vertical bending

- **Agreement:** The predicted vertical tip deflection is **0.282432 mm** (beam theory) versus **0.277766 mm** (3D FEA face fit), a difference of **1.65%**, with FEA slightly smaller.
- **Extracting the deflection:** Fit the displacement vectors of all end-face vertices to a rigid-section translation plus rotation, `u(r) ≈ u₀ + θ × r`. The fitted vertical translation at the face centroid is `v_L`. This is a better comparison to centerline beam theory than taking the maximum displacement of one surface node.
- Under positive vertical thrust, the beam curves upward. The longitudinal bending stress is **compressive on the +y (top) side** and **tensile on the −y (bottom) side**, with magnitude greatest near the clamp in the simple beam picture.

## Step 2 — Bending in a second plane

- The same 250 gf force produces less lateral movement: **0.070608 mm** by beam theory and **0.071026 mm** by FEA, compared with approximately **0.282432 mm** and **0.277766 mm** vertically. The beam-theory vertical deflection is exactly **4 times** the lateral deflection; the FEA ratio is about **3.91**.
- The moments of area are **I_y = 6666.7 mm⁴** and **I_z = 1666.7 mm⁴**. Because `EI_y` is four times `EI_z`, the beam is stiffer when bending sideways (`Fz`) than vertically (`Fy`).

## Step 3 — Thrust and motor reaction moment

- With `Fy + My`, the beam compliance matrix predicts nonzero **`v_L`, `w_L`, `theta_y`, and `theta_z`**. Axial displacement `u_L` and twist `theta_x` are zero in the ideal beam model.
- The fitted vertical deflection remains about **0.277769 mm** (versus **0.277766 mm** under `Fy` alone). The motor moment adds **`w_L = −0.013129 mm`** laterally, about **4.73%** of the vertical displacement, plus a lateral bending rotation. Beam theory predicts **`w_L = −0.013239 mm`**.
- A moment about the **motor's vertical y-axis** causes lateral bending of the arm about y; it is not torsion about the arm's **x-axis**. Reversing propeller rotation reverses the signs of `My`, `w_L`, and `theta_y`, while the vertical-thrust response stays essentially unchanged in the linear model.

## Step 4 — Torsion

- Under `Fy`, the tip center translates vertically because the arm bends. Under pure `Mx`, the cross-section principally **rotates about x**, so its center has almost no lateral or vertical translation; the sides move in opposite directions. **Tip twist angle** is therefore the appropriate torsional response rather than tip-center displacement.
- The tip twist is **0.026513°** from beam theory and **0.026154°** from the finite-element face fit, a difference of **1.35%**. The torsion case develops shear stresses (`τ_xy` and `τ_xz`) and cross-sectional warping rather than the same longitudinal bending-stress pattern as `Fy`.
- The small disagreement can arise because Saint-Venant beam torsion uses an approximate rectangular-section torsion constant and idealized warping, whereas the 3D model imposes a fully clamped root and resolves three-dimensional shear and warping.

## Model limitations

The real 3D-printed quadcopter arm will not be a uniform, isotropic, perfectly clamped rectangular beam. Print-layer orientation, infill, bolt holes, and the arm-to-body joint could change stiffness, stresses, and deflections. These results therefore characterize **the assignment's prescribed idealized arm**, not a validated flight-ready frame.

*Method note:* The FEA face-fit values were calculated with an independent implementation of the notebook's specified 3D quadratic-tetrahedron elasticity model, using the same nominal geometry, material, loads, 16 × 4 × 4 mesh divisions, and end-face least-squares fit. They are not exported from an executed Colab notebook; small differences from the notebook's particular tetrahedralization may occur. The calculations were checked against load-resultant balance and elastic strain-energy/work equality.
