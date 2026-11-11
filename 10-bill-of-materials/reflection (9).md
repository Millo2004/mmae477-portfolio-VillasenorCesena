# Reflection — bill of materials (7-inch drone)

**Partners:** Emilio Villasenor and Veer Thakkar
**Design date:** 2026-11-10  
**Status:** Joint review and physical checks are still required; reported figures are a design screening, not test results.

## Design

- **Chosen design:** 7-inch, 6S, four NEEBRC 2806.5-1300KV motors, Gemfan 7042 two-blade propellers (Gemfan 7040 three-blade as a test alternative), Zeee 6000mAh LiPo, RadioMaster Pocket ELRS/RP1, and GEPRC F745 BT + H60 BLS 60A flight-control stack. A custom-printed frame is the structure; it is **not purchased as a separate frame** and there is **no electronics-cover line**. This configuration prioritizes a 20-minute endurance goal and future room for autonomy, but it is not yet proven rainproof.
- **What changed:** Earlier work used smaller motors/5-inch props, a different battery and controllers, and a 6061-T6 frame for prior FEA. Those structural FEA results cannot be assumed valid for the larger 7-inch printed frame and heavier 833g battery. New design changes are documented in `DECISIONS.md` entries 5 onward.

## Propulsion (results from `python propulsion_check.py`)

- **Input provenance:** The supplied NEEBRC manufacturer's 25.2V chart lists the 7042 at **300gf/2.1A/53W/8430rpm**, **495gf/3.9A/98W/10540rpm**, and max **2200gf/48A/1210W**. For 7040 it lists 300gf/2.3A/58W/8930rpm, 495gf/4.1A/103W/11500rpm, and max 2500gf/46A/1159W. These are vendor bench data, not independent tests, and the maximum-throttle RPM is **not reported**.
- **Mass and hover:** At **1,334.5g provisional all-up mass**, with a **150g unmeasured custom frame**, each motor requires **333.6gf**. For 7042, interpolation gives approximately **2.41A and 60.76W per motor** at 25.2V. These are interpolations between test rows, not actual flight measurements.
- **Thrust margin:** 333.6/2200 ≈ **15.2%**, passing the lecture target <=35% on the manufacturer's table.
- **Hover throttle <60%:** **Not yet demonstrated.** A comparison of RPM to another test-row RPM or KV×voltage is **not** a measured throttle-command percentage; the test chart lacks throttle/duty data. This requirement needs bench measurement or a reliable ESC command-to-RPM test.
- **ESC rating:** With 7042, minimum 1.2×48A=**57.6A**; the **GEPRC 60A passes**. The Amazon MicoAir 50A alternative fails (50<57.6). With 7040, minimum 55.2A; GEPRC passes, MicoAir fails.
- **Battery advertised current:** 6Ah×100C=**600A** versus four motors×48A=**192A**; nominal lecture arithmetic passes. This **does not** prove the battery, EC5 connector or lead can actually withstand 192A continuous. Those parts of the power path remain unvalidated and must be engineered before full-power operation.
- **Hover endurance:** Using 80% of nominal 133.2Wh battery energy, the measured-table electrical input power interpolated at hover, and a **10W assumed auxiliary load**, `propulsion_check.py` gives an idealized 7042 hover time of approximately **25 minutes**. A 20% power increase (wind/maneuver allowance) gives approximately **21 minutes**. The flight is **not guaranteed** to meet 20 minutes; actual battery voltage, temperatures, gusts, converter and propeller losses, and final frame mass may reduce endurance. The course baseline only aims for 5 minutes; the 20-minute goal is our design objective.
- **Torque/thrust coefficients:** Static thrust coefficient `k_T` can be inferred from the manufacturer thrust and RPM entries, via T/omega². Shaft torque is **not measured** in the chart; `k_Q` is only a low-confidence proxy using Kt≈60/(2pi Kv) and motor current without the unknown no-load current or losses. We do **not** treat that proxy as a validated propeller drag torque. See code output for the 1100gf row and comparison to the earlier 15mm Lab 07 ratio.

## Mass and what comes later

- The aircraft inventory (motors, one fitted 7042 prop set, one GEPRC stack, battery, straps, power wiring, hardware, RP1 receiver, and future camera/computer/coating) contributes **1,184.5g**. The provisional **150g printed frame** brings it to **1,334.5g**. This excludes the ground transmitter, its 18650 cells, spare props, and filament still on spools.
- **Placeholder components/masses:** frame 150g; battery straps 17g; EC5 mating lead 20g; hardware 12g; harness/capacitor 5g; future Pi 12g, camera 16g, coating 2g; receiver mass approximated. Actual custom frame weight and fastener mass must be measured. All later **airborne** parts are included in the total mass even if deferred financially.
- The new custom frame must accept **19×19mm M3** motor mounts and the **30.5×30.5mm** controller stack. It must leave space for the **155.5×48.5×51.5mm, ~833g battery**, 7-inch propeller sweep, vibration isolation, RP1 receiver antennas, protected Pi/camera locations and ESC cooling. These clearances remain CAD tasks rather than demonstrated fits.

## Print readiness

- **Least certain dimensions:** frame arm spacing and battery retention/clearance (especially seven-inch rotor discs around a large battery), exact fastener length into the 2806.5 motors, and stack mounting-hole diameter (4mm board holes requiring M3 vibration dampers). All require caliper checks before printing structural parts.
- **What was printed first?** None has been independently confirmed in this 7-inch redesign. Our **first planned print** is a small motor-mount + stack-hole fit coupon, rather than wasting filament on a complete frame. Older 5-inch CAD/FEA prints are not evidence of this geometry's fit or strength.

## Using AI

- AI helped identify officially supported autopilots, find comparable props and batteries, compare retailer listings and document current calculations.
- AI also produced errors: it mistakenly multiplied a **four-motor pack** by a quantity of four, reported incompatible XT90 cabling for an EC5 battery, suggested unsupported F722 boards, and previously presented unavailable/ambiguous SpeedyBee listings as choices. We corrected those through the package contents, published diagrams and ArduPilot's official board support page, then logged the corrections in `ai-log.md`.

## Still uncertain before ordering

1. **Seller checkout price/stock, delivery and actual SKU** for GEPRC and Amazon components. The selected BOM estimates **$463.58** before taxes/shipping, so $36.42 headroom may not cover tax/shipping.
2. **True printed-frame weight and structural integrity**, particularly full-throttle stress, motor mounts and battery-strapping loads. Earlier 5-inch FEA cannot justify the 7-inch frame.
3. **EC5 lead + connector continuous-current rating** vs the 192A four-motor theoretical maximum. Plug compatibility alone is insufficient. Select a demonstrably safe power harness and verify heat/voltage drop before motors are powered at high load.
4. **True hover throttle, measured shaft torque and hover-time** with the final airframe (including a realistic electrical load) must be tested. The manufacturer's chart has no throttle-command percentage.
5. **Radio and firmware integration** (ELRS major versions, UART pinout, failsafe and kill switch), ESC cooling and splash management. We do not claim the electronics are waterproof.

**Decision pending:** The proposed 60A GEPRC configuration is the engineering baseline; no purchase or flight should be authorized solely from these estimates.
