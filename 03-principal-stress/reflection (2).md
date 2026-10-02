# Reflection — principal stresses at two stations

## Carried forward from 02

- Plate width, b (mm):12.7
- Plate thickness, h (mm): 3.175
- Material (CF or aluminum): Aluminum
- V(0), self-weight included, from `02` (gf): 112.64
- M(0), self-weight included, from `02` (gf·mm): 14300.14
- V(60), self-weight included, from `02` (gf): 119.17
- M(60), self-weight included, from `02` (gf·mm): 7346.03

## Cross-section properties (same at both stations)

- Area, A = b h (mm²): 40.3225
- Moment of inertia, I = b h^3 / 12 (mm^4): 33.8730
- c = h / 2 (mm): 1.5875

## Root (x = 0)

**Neutral axis**
- tau_xy = 1.5 V(0) / A (gf/mm²): 4.1902
- sigma_1 (gf/mm²): 4.1902
- sigma_2 (gf/mm²): -4.1902
- theta_p (degrees): 45
- sigma_vM (gf/mm²): 7.2577

**Top surface**
- sigma_x = 6 M(0) / (b h^2) (gf/mm²): 670.194
- sigma_1 (gf/mm²): 670.194
- theta_p (degrees): 0
- sigma_vM (gf/mm²): 670.194


## Mid-span (x = 60 mm)

**Neutral axis**
- tau_xy = 1.5 V(60) / A (gf/mm²): 4.4331
- sigma_1 (gf/mm²): 4.4331
- sigma_2 (gf/mm²): -4.4331
- theta_p (degrees): 45
- sigma_vM (gf/mm²): 7.6784

**Top surface**
- sigma_x = 6 M(60) / (b h^2) (gf/mm²): 344.281
- sigma_1 (gf/mm²): 344.281
- theta_p (degrees): 0
- sigma_vM (gf/mm²): 344.281
  
## Sanity checks

- Root neutral axis: does sigma_1 - sigma_2 equal 2 * tau_xy? 
  Yes. 4.1902 - (-4.1902) = 8.3804, and 2(4.1902) = 8.3804.

- Root top surface: does sigma_1 equal your sigma_x there?
  Yes.

- Mid-span neutral axis: does sigma_1 - sigma_2 equal 2 * tau_xy?
  Yes. 4.4331 - (-4.4331) = 8.8662, and 2(4.4331) = 8.8662.

- Mid-span top surface: does sigma_1 equal your sigma_x there?
  Yes.

- Did both top-surface sigma_vM values come out equal to their sigma_x?
  Yes.

## Root vs. mid-span — thinking ahead to FEA

- The root top surface has the largest sigma_vM at 670.194 gf/mm². This makes sense because the bending moment is largest at the root.

- I expect the mid-span hand calculation to match FEA more closely. The root is near the actual constraint/joint, where the stress field is more complicated and the simple beam-theory assumptions are less accurate.

- In the FEA contour plot, I would compare the von Mises stress at the same locations used in the hand calculations, rather than just comparing to the maximum stress anywhere in the model.

## Anything still hard to pin down

*(What's still an assumption or a guess here, and why? Real gaps are fine
to name.)*
