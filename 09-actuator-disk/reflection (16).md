# Actuator-Disk Lab — Derivations and Reflection

**Name:** Emilio Villasenor

## Part A — Tip-speed dimensional analysis

**A1.** Thrust has dimensions [T] = M L t^(-2), air density [rho] = M L^(-3), blade-tip speed [U_tip] = L t^(-1), and propeller diameter [D] = L. Assuming T = C_T,U rho^a U_tip^b D^c, the dimensions of the right-hand side are M^a L^(-3a+b+c) t^(-b). Matching exponents gives a = 1, b = 2, and -3a+b+c = 1, so c = 2. Therefore,

`T = C_T,U * rho * U_tip^2 * D^2`, where `C_T,U = T/(rho*U_tip^2*D^2)` is dimensionless.

**A2.** The blade-tip speed is `U_tip = Omega*D/2`. Substituting,

`T = C_T,U*rho*(Omega*D/2)^2*D^2 = (C_T,U/4)*rho*Omega^2*D^4`.

Comparing with `T = C_T,Omega*rho*Omega^2*D^4` gives `C_T,Omega = C_T,U/4`, or `C_T,U = 4*C_T,Omega`. Both describe the same thrust; only the characteristic speed used to normalize it changes.

**A3.** For geometrically similar propellers with approximately constant thrust coefficient, fixed `Omega` gives `U_tip` proportional to `D`, and hence `T` proportional to `D^4`. If `U_tip` is held fixed instead, `T` is proportional to `D^2`. This difference occurs because increasing diameter at fixed angular speed also raises blade-tip speed, whereas fixed tip speed requires lowering angular speed as diameter grows. These trends assume similar aerodynamic operating conditions.

## Part B — Actuator-disk assumptions and mass conservation

**B1.** The streamtube is a control volume bounded by streamlines, so air passes through its inlet and outlet but does not cross its sides. In ideal hover the rotor draws initially stationary air downward, adds pressure across an infinitesimally thin disk, and leaves a faster far wake. The model assumes steady incompressible axial flow; uniform speed at the disk; no swirl, viscosity, blade losses, ground effect, or rotor–rotor interference; and hydrostatic ambient pressure far away. Since the velocity increases from near zero far upstream to `vi` at the disk and `vw` in the wake, continuity requires the streamtube's cross-section to change. A fixed-area cylinder from stationary upstream air would incorrectly predict zero mass flow.

**B2.** For disk area `A = pi*D^2/4` and downward speed `vi`, mass conservation gives `m_dot = rho*A*vi`. With pressure perturbations measured relative to ambient hydrostatic pressure, the pressure jump from just above to just below the disk is `Delta_p = p'^+ - p'^-`. The ideal rotor produces upward thrust magnitude `T = A*Delta_p`; it exerts an equal downward force on the air.

## Part C — Momentum conservation

**C1.** Take downward as positive for air momentum. For a streamtube with zero far-upstream velocity and a developed downstream wake of speed `vw`, the steady axial momentum equation is `sum(F_downward on air) = m_dot*(vw - 0)`. The rotor's downward force on the air is `T`, so `T = m_dot*vw`. Substituting the mass flow through the disk gives `T = rho*A*vi*vw`.

**C2.** Momentum and continuity supply one equation involving two unknown speeds (`vi` and `vw`) once thrust is known. We need a further relationship describing how the pressure/energy changes through the rotor flow. Bernoulli along the flow above and below the disk supplies that relationship. The vanishing far-upstream speed is compatible with finite disk mass flow because the ideal far-upstream streamtube area becomes very large rather than remaining equal to `A`.

## Part D — Bernoulli and the pressure jump

**D1.** Define pressure perturbation as `p' = p_abs - p_h`, with the ambient hydrostatic field satisfying `dp_h/dz = -rho*g`. Because `p_h + rho*g*z` is constant at constant density, Bernoulli within a region receiving no rotor work becomes `p' + rho*V^2/2 = constant`. From stationary far upstream (`p' = 0`, `V = 0`) to just above the disk (`V = vi`),

`0 = p'^- + (rho/2)*vi^2`, so `p'^- = -(rho/2)*vi^2`.

From just below the disk (`V = vi`) to the far wake (`p' = 0`, `V = vw`),

`p'^+ + (rho/2)*vi^2 = (rho/2)*vw^2`, so `p'^+ = (rho/2)*(vw^2 - vi^2)`.

**D2.** Subtracting these expressions gives `Delta_p = p'^+ - p'^- = (rho/2)*vw^2`, and hence `T = A*Delta_p = (rho*A/2)*vw^2`. Equating this to the momentum result `T = rho*A*vi*vw` gives `vi = vw/2` for a nonzero wake speed, i.e. `vw = 2*vi`. Therefore, the actuator-disk thrust equation is `T = 2*rho*A*vi^2`.

**D3.** Bernoulli cannot be carried unchanged across the disk because the rotor performs work on the air there: it creates a pressure discontinuity even though the flow speed is continuous through an infinitesimally thin ideal disk. Gravity has not been ignored; its hydrostatic pressure variation is already subtracted when defining `p'`. Separately, the vehicle still has weight `Mg`, which must be balanced by total rotor thrust to hover.

## Part E — Power and diameter

**E1.** Rearranging `T = 2*rho*A*vi^2` gives `vi = sqrt(T/(2*rho*A))`. The pressure rise transfers ideal induced power equal to the disk volume flow times the pressure rise:

`Pi = Delta_p*A*vi = T*vi = T^(3/2)/sqrt(2*rho*A)`.

The units check: `T*vi` has units `(N)*(m/s) = kg*m^2/s^3 = W`; `Delta_p*A*vi` has units `(Pa)*(m^3/s) = W`.

**E2.** For `N` identical noninteracting rotors, each holds `T = Mg/N`. Total ideal induced hover power is

`Ptot = N*(Mg/N)^(3/2)/sqrt(2*rho*A) = (Mg)^(3/2)/sqrt(2*rho*N*A)`.

Using `A = pi*D^2/4` gives

`Ptot = (Mg)^(3/2)/(D*sqrt(pi*rho*N/2))`.

Thus at fixed total vehicle weight, air density, and rotor count, `Ptot` scales as `1/D`.

**E3.** This result predicts a lower bound for the power required to impart downward momentum to air; it does **not** account for blade-profile drag, swirl, propeller pitch, motor/ESC losses, required RPM, weight and stiffness of larger propellers, tip clearance, or structural and control limits. An 8-inch propeller might require changes to the motor or frame even if its ideal induced power is lower.

## Part F — Inflow ratio and model limitations

**F1.** Define `lambda = vi/U_tip`, where `U_tip = Omega*D/2`. Substituting `vi = lambda*U_tip` into actuator-disk theory:

`T = 2*rho*A*(lambda*U_tip)^2 = 2*rho*(pi*D^2/4)*lambda^2*U_tip^2 = (pi/2)*lambda^2*rho*U_tip^2*D^2`.

Comparison with `T = C_T,U*rho*U_tip^2*D^2` yields `C_T,U = (pi/2)*lambda^2`. This connects the tip-speed scaling coefficient to the ideal rotor's inflow ratio; it does not supply `lambda` numerically unless rotor speed/flow information is available.

**F2.** Neither dimensional analysis nor momentum theory can determine commercial-propeller hover RPM by itself. The thrust coefficient or inflow ratio is unknown without blade geometry, pitch, aerodynamic performance data, or measured/tested propeller thrust versus RPM under the relevant load. Motor `KV` times voltage approximates unloaded rotational speed, **not** loaded hover RPM; a motor/propeller torque balance is needed too.

## Part G — Your quadcopter

**G1. Design inputs and units.** My current proposed aircraft is a manually piloted, approximately 7-inch quadcopter with NEEBRC 2806.5 1300KV motors, Gemfan Flash 7042 two-blade propellers, a 6S 6000mAh battery, and a custom printed frame. The estimated all-up mass is `M = 1.3345 kg` (1,334.5 g), taken from our updated Assignment 10 BOM. It includes the 833 g battery, four motors, one installed set of propellers, controller/receiver and accessories, future onboard camera/computer allowances, and an **unmeasured 150 g frame allowance**. It excludes the handheld transmitter, unused spare propellers, and unprinted filament. This is an estimate, not a weighed airframe. The installed propeller diameter is `D = 7 in * 0.0254 m/in = 0.1778 m`; the hypothetical comparison is a commercially sized 8-inch rotor, `D_comp = 8 in * 0.0254 = 0.2032 m`. Because the 7-inch frame has not been validated for 8-inch propeller clearance, the 8-inch choice is an aerodynamic comparison **only**, not a qualified replacement.

**G2. Actuator-disk calculation.** At `rho = 1.225 kg/m^3`, `g = 9.81 m/s^2` and `N = 4`, the total weight is `Mg = 13.091445 N`, so each rotor must provide

`T = Mg/N = (1.3345*9.81)/4 = 3.272861 N`.

The 7-inch swept area per rotor is

`A = pi*D^2/4 = pi*(0.1778)^2/4 = 0.02482867 m^2`.

From the ideal actuator-disk equations:

- `vi = sqrt(T/(2*rho*A)) = 7.33507 m/s` (downward air speed at the disk).
- `vw = 2*vi = 14.67013 m/s` (downward speed in the far wake).
- `Delta_p = T/A = 131.8178 Pa` (pressure jump across the disk).
- `m_dot = rho*A*vi = 0.223097 kg/s` per rotor.
- `Pi = T*vi = Delta_p*A*vi = 24.00666 W` per rotor.
- `Ptot = 4*Pi = 96.02662 W` for the four identical ideal rotors.

A momentum cross-check gives `m_dot*vw = 3.272861 N`, equal to `T`. For reference, the modeled pressures relative to hydrostatic ambient are `p'^- = -32.9545 Pa` above the disk and `p'^+ = 98.8634 Pa` below it, whose difference is `Delta_p`. These are not measured pressure values.

**G3. Rotor diameter comparison.** At the same vehicle mass, number of rotors and air density, an 8-inch disk has `A_comp = pi*(0.2032)^2/4 = 0.03242928 m^2` per rotor. Its ideal induced velocity is `vi_comp = 6.41818 m/s`; total ideal induced hover power is `P_comp = 84.02329 W`. The ratio is

`P_comp/Ptot = 84.02329/96.02662 = 0.87500 = D/D_comp = 7/8`.

Thus the ideal induced power is 12.5% lower for 8-inch disks under these fixed-mass assumptions. This does not prove that an actual 8-inch propeller would consume less battery power: larger blades may change blade drag, motor load, required RPM, stiffness, mass, and current demand. The existing frame/motor clearances and structural margins have not been checked for 8-inch props.

**G4. Connecting blade and air speeds (conditional).** I leave `hover_rotor_rpm`, `inflow_ratio`, and `thrust_coefficient_tip_speed` **blank** in `results.csv`, as the README permits. The available NEEBRC/Gemfan test table contains RPM at selected test thrusts and at 25.2 V but not a verified **loaded hover RPM at this aircraft's estimated mass and actual operating battery voltage**. Interpolating a tested point could produce an exploratory estimate, but it would not be a measured hover speed for this final aircraft. Because `Omega`, `U_tip`, and hence `lambda = vi/U_tip` cannot be established reliably here, I report the symbolic identity `C_T,U = (pi/2)*lambda^2` instead of inventing numerical values. A tachometer measurement at the actual hover condition or a reliable exact-combination propeller map would allow them to be calculated later.

## Final synthesis

The expressions `T = C_T,U*rho*U_tip^2*D^2` and `T = 2*rho*A*vi^2` describe the same thrust, using blade-tip speed and induced air speed respectively. Dimensional analysis gives the permitted scaling and a coefficient that must come from aerodynamic information; ideal actuator-disk theory relates thrust, mass flow, pressure jump, and minimum induced power. They cannot alone establish loaded RPM, real propeller efficiency, or the electric power a commercial motor–propeller system will draw without further aerodynamic and electrical test data.
