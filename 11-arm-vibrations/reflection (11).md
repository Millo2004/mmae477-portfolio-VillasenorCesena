# Quadcopter arm vibrations — reflection

**Name: Emilio Villasenor**  
**Design:** Preliminary 7-inch quadcopter, NEEBRC 2806.5 1300KV motor, Gemfan Flash 7042 (two blades). This is an *individual* computational lab. The 7-inch frame CAD has not been finalized; all structural dimensions below are provisional modeling choices.

## Part 1 — Geometry and approximate natural frequencies

**Q1.** I modeled one arm as a **uniform, solid PETG rectangular cantilever**, clamped at the frame and carrying one motor at its tip. Chosen inputs: **L = 0.130 m** (130 mm from the assumed root to motor center), **hy = 0.008 m** (8 mm vertical height), **bz = 0.018 m** (18 mm lateral width), **E = 1.50 × 10⁹ Pa**, **rho = 1,270 kg/m³**, and **motor mass = 0.055 kg** (55 g). The shape and dimensions are an illustrative representation of the *planned* 7-inch printed arm, not measured CAD; the beam model assumes 100% solid material and perfectly rigid root attachment. E and density are representative of Prusament PETG printed specimens/filament, not a certified measurement of the filament eventually purchased ([PETG technical datasheet](https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2023/10/9f8d2165-tds_prusament-petg_n_en.pdf)).

The beam area is **144 mm²**, its mass is **23.774 g**, and the bending rigidities are **EIz = 1.152 N·m²** (vertical motion) and **EIy = 5.832 N·m²** (lateral motion). The Part 1 spring–mass estimates are:

| Configuration | Vertical, Hz | Lateral, Hz |
|---|---:|---:|
| Bare beam | 84.323 | 189.726 |
| With 55 g tip motor | 25.641 | 57.693 |

Vertical bending is softer because **hy < bz**, so Iz = bz·hy³/12 is smaller than Iy = hy·bz³/12. Adding the motor greatly lowers both frequencies by increasing moving mass without increasing stiffness. The model excludes **torsion** (and also axial and coupled frame modes).

## Part 2 — Finite-element predictions

**Q2.** I completed the required coding task by adding the **same 0.055 kg motor point mass** to the **tip-displacement diagonal entry** of the mass matrix for each separate bending model, leaving the stiffness matrices unchanged. Using 12 elements, the first FE frequencies were **83.105 Hz vertical and 186.986 Hz lateral** for the bare beam, versus **25.638 Hz vertical and 57.686 Hz lateral** with the motor. This is an approximately **69.1% reduction** in either direction. The bare FE results are **1.44% below** the Part 1 estimates, and the with-motor frequencies differ by less than **0.02%** from the equivalent spring–mass estimates. The estimates and FE results agree well for the first bending modes; the FE model can also resolve higher modes.

## Part 3 — Mode shapes and mesh convergence

**Q3.** The first vertical mode has one overall bending lobe and no internal displacement node. The second has an additional bending lobe and one internal node, while the third has still more curvature and two internal nodes; the normalized shapes are not predictions of absolute displacement. With **2 versus 32 elements**, the first vertical frequency was approximately **25.64 versus 25.64 Hz**, whereas the third was **1,393.98 versus 1,190.89 Hz** (a difference of about **17.1%** relative to the 32-element result). The third mode is much more mesh-sensitive because its shorter-wavelength, higher-curvature shape needs more elements. At 16–32 elements, the third frequency nearly converges (~1,190.92–1,190.89 Hz).

## Part 4 — Motor and propeller excitation

**Q4.** The selected propulsion hardware is the **NEEBRC 2806.5 1300KV motor with a Gemfan 7042 two-blade propeller**. The motor supplier's test table supplied for our BOM reports **8,430 RPM at 300 gf** and **15,370 RPM at 1,100 gf** using this propeller at **25.2 V**. I chose **rpm_low = 8,430** and **rpm_high = 15,370** as a *documented loaded operating interval*, not the entire possible RPM range or a constant-speed flight condition. The table's intermediate RPM/thrust data set an interpolated reference mean thrust of about **6.341 N at 11,900 RPM**; the program uses illustrative quadratic RPM scaling rather than measured time-varying forces. Forcing assumptions are **damping ratio zeta = 0.03**, **equivalent unbalance mass = 0.00015 kg at 0.002 m eccentricity**, **BPF ripple = 2%** of estimated mean thrust, and **2×BPF ripple = 0.4%**.

**Lateral 1P** imbalance occurs once per rotor revolution; **vertical BPF (2P)** is a hypothetical thrust fluctuation at twice the rotation frequency; **vertical 2×BPF (4P)** is its second harmonic. A perfectly symmetric, balanced two- or three-blade rotor in uniform flow can produce nearly constant *total* thrust: a blade count alone does not create thrust ripple. The computed peak tip-amplitude values over the chosen interval are **0.005940 mm (1P lateral)**, **0.0005137 mm (BPF vertical)**, and **1.831×10⁻⁵ mm (2×BPF vertical)**. These depend on the assumed loads, not measured drone vibrations.

**Q5.** With the motor attached, the first three vertical bending frequencies are **25.638, 373.555, and 1,190.990 Hz**, and the first three lateral frequencies are **57.686, 840.498, and 2,679.727 Hz**. Within 8,430–15,370 RPM, the clearest forcing-frequency match is **two-blade BPF with the *second vertical mode* at ~11,207 RPM** (2·RPM/60 = 373.6 Hz). None of the first three lateral 1P modes match inside this interval, and the third vertical 2×BPF match (~17,865 RPM) is above it. Including the higher modes changes the baseline 2×BPF prediction by only about **1–9%** across the interval (e.g., ~0.01687 vs ~0.01831 µm at 8,430 RPM for first mode alone versus three modes); there is no strong 2×BPF resonance *within* the interval for the original geometry. Using three blades would move the second-mode BPF match to about **7,471 RPM**, below the assumed interval, if all other variables and forcing fractions remained unchanged. This is a frequency comparison, not evidence that one propeller produces more or less physical thrust ripple. A frequency match can still yield a small displacement if the excitation force or modal participation is small, or damping is sufficient; these amplitudes are idealized.

## Part 5 — Design sensitivity

**Q6.** The program increased one dimension at a time by **15%**, keeping the other two dimensions, PETG properties, and the motor mass constant. The baseline motor-attached frequencies were **25.638 Hz vertical** and **57.686 Hz lateral**, with a **23.774 g** beam.

| Separate change | Δ first vertical frequency | Δ first lateral frequency | New beam mass |
|---|---:|---:|---:|
| Length +15% | −19.47% | −19.47% | 27.341 g |
| Width +15% | +6.50% | +22.47% | 27.341 g |
| Height +15% | +22.47% | +6.50% | 27.341 g |

Increasing **height** has the greatest effect on vertical bending, while increasing **width** has the greatest effect on lateral bending; increasing **length** lowers both first frequencies substantially. By the program's **largest average absolute percentage shift** criterion, **length +15%** is selected for `results.csv`: **27.341 g**, **20.646 Hz vertical**, and **46.453 Hz lateral**. It adds **3.567 g per arm** (about **14.3 g across four arms**) over this idealized baseline.

**A lower first-mode frequency is not automatically safer.** It moves the first modes farther below the assumed motor forcing band, but it shifts the *second* vertical mode to **~283.43 Hz**, giving a two-blade BPF match at **~8,503 RPM**, near the bottom of our range. It also shifts the *third* vertical mode to **~901.64 Hz**, creating a **2×BPF match at ~13,525 RPM** inside the range. Thus the length increase **does not improve overall resonance separation**, despite moving the fundamental down. Real printed-root stiffness and actual operating/loading frequencies need validation before choosing new dimensions.

## Optional — CAD modal analysis

**Q7 (optional).** Not performed. The new 7-inch CAD model is not finalized, and the assignment explicitly permits completion of the computational parts using an approximate uniform rectangular beam. No CAD modal frequency is claimed.
