#!/usr/bin/env python3
"""MMAE 477 Assignment 10 — 7-inch propulsion check (reproducible, stdlib only).

Partners: Emilio Villasenor and Veer Thakkar

SOURCE A: user-supplied NEEBRC 2806.5-1300KV manufacturer thrust-test image
          image(20261106-180012).png (25.2 V; 7042 and 7040 tables).
SOURCE B: uploaded Electric Motors for Drones.pdf, p.18 (five criteria).
SOURCE C: frozen part-mass inputs copied from the 7-inch design BOM at the
          time this standalone script was prepared; 150g frame is an ASSUMPTION.
Product source references: https://www.amazon.com/dp/B0D3X8GVQ9 ;
https://geprc.com/product/geprc-taker-f745-bt-8bit-60a-stack/

No actual throttle-duty curve, motor no-load current, mechanical torque, CAD frame
mass, battery discharge curve, or calibrated flight-test energy data is available.
The results are engineering screening estimates, NOT flight approval.
"""
from pathlib import Path
from math import pi
GEPRC_ESC_A = 60.0
AMAZON_ESC_A = 50.0
BATTERY_CELLS = 6
BATTERY_AH = 6.0
BATTERY_C_ADVERTISED = 100.0
BATTERY_NOMINAL_V = 22.2
TEST_V = 25.2
USABLE_FRACTION = 0.80
AUX_POWER_W = 10.0  # ASSUMPTION; includes receiver and future computer/camera
FRAME_G = 150.0  # UNMEASURED 3D-printed frame, not purchased in BOM
KV_RPM_PER_V = 1300.0
DIAMETER_M = 7.0 * 0.0254

# NEEBRC image, 25.2V, (thrust_gf, current_A, input_electrical_W, RPM).
# Manufacturer 'Max' rows omit RPM. Do not invent a full-throttle RPM value.
CURVES = {
 'Gemfan 7042 two-blade': [
   (300,2.1,53,8430),(495,3.9,98,10540),(698,5.3,134,12360),
   (905,9.3,234,13960),(1100,12.5,315,15370),(2200,48.0,1210,None)],
 'Gemfan 7040 three-blade': [
   (300,2.3,58,8930),(495,4.1,103,11500),(698,6.3,159,12760),
   (905,9.3,234,14500),(1100,12.5,315,15680),(2500,46.0,1159,None)]
}

def interpolate(curve, thrust_gf):
    if not curve[0][0] <= thrust_gf <= curve[-1][0]:
        raise ValueError(f'Hover thrust {thrust_gf:.1f} gf OUTSIDE {curve[0][0]}–{curve[-1][0]} gf table. Extrapolation refused.')
    for lower, upper in zip(curve, curve[1:]):
        if lower[0] <= thrust_gf <= upper[0]:
            r = (thrust_gf-lower[0])/(upper[0]-lower[0])
            data={}
            for idx,key in ((1,'current_A'),(2,'power_W'),(3,'rpm')):
                a,b=lower[idx],upper[idx]
                data[key]=None if a is None or b is None else a + r*(b-a)
            return data
    raise AssertionError('Missing interpolation interval')

def motor_coefficients(curve):
    # Pick 1100gf RPM row for consistent motor-specific prop coefficient estimates.
    thrust_gf,current,power,rpm=curve[-2]
    omega=rpm*(2*pi/60)
    thrust_N=thrust_gf*0.00980665
    # Approximation only: Kt*current includes no-load current and losses.
    kt=60/(2*pi*KV_RPM_PER_V)
    q_approx=kt*current
    return {
      'kT_N_s2_per_rad2': thrust_N/omega**2,
      'kQ_PROXY_Nm_s2_per_rad2':q_approx/omega**2,
      'motor_Kt_Nm_per_A':kt,
      'Q_proxy_Nm_at_1100gf':q_approx,
      'Q_over_T_proxy_mm':1000*q_approx/thrust_N,
      'rpm_1100':rpm,
    }

# Standalone mass inventory (grams installed on the aircraft).
# These are explicitly embedded here; the script does NOT read bom.csv or any
# other external files. Update a value below when actual CAD/scale mass changes.
# The 7040 three-blade props are comparison parts, not installed at the same
# time as the baseline 7042 two-blade set. Spare props, radio transmitter, and
# unprinted PETG filament are not counted in aircraft mass.
INSTALLED_MASS_G = {
    'motors_4': 220.0,            # NEEBRC four-pack, 55g per motor
    'propellers_4': 22.0,        # 7042 2-blade, one set of four; no spares
    'geprc_stack': 23.3,         # selected GEPRC F745 BT + 60A ESC
    'battery': 833.0,            # Zeee 6S 6000mAh EC5
    'RP1': 2.2,                  # ELRS receiver, assumed installed
    'battery_straps': 17.0,
    'power_lead': 20.0,
    'screws_standoffs': 12.0,
    'signal_harness': 5.0,
    'later_pi': 12.0,             # future payload allowance
    'later_camera': 16.0,        # future payload allowance
    'later_coating': 2.0,        # future coating allowance
}

def aircraft_mass():
    # Return a copy so callers cannot accidentally alter the fixed inventory.
    inventory = INSTALLED_MASS_G.copy()
    return inventory, sum(inventory.values()) + FRAME_G

def run():
    inventory,mass_g=aircraft_mass()
    print('7-INCH PROPULSION SCREEN (NEEBRC 2806.5-1300KV, 6S)')
    print('='*70)
    print('Mass excluding frame = {:.1f}g; assumed custom frame = {:.1f}g'.format(sum(inventory.values()),FRAME_G))
    print('All-up aircraft mass (including future airborne equipment) = {:.1f}g'.format(mass_g))
    print('No purchased frame/pod line; mass placeholder must be replaced after CAD')
    print('Hover per motor = {:.3f}gf'.format(mass_g/4))
    print('Battery pack nominal energy = {:.2f}Wh; usable = {:.2f}Wh'.format(BATTERY_AH*BATTERY_NOMINAL_V,BATTERY_AH*BATTERY_NOMINAL_V*USABLE_FRACTION))
    print('Battery nominal advertised C-current = {:.1f}A (NOT measured connector rating)'.format(BATTERY_AH*BATTERY_C_ADVERTISED))
    print()
    for name,curve in CURVES.items():
        hover=interpolate(curve,mass_g/4)
        full=curve[-1]
        coeff=motor_coefficients(curve)
        esc_required=1.2*full[1]
        thrust_ratio=(mass_g/4)/full[0]
        power=4*hover['power_W']+AUX_POWER_W
        ideal_time=60*BATTERY_AH*BATTERY_NOMINAL_V*USABLE_FRACTION/power
        margin_time=ideal_time/1.20 # 20% more average electric power (wind/maneuvers)
        # Ratio of hover rpm to *last measured partial-load* speed is NOT true throttle.
        rpm_proxy=hover['rpm']/coeff['rpm_1100'] if hover['rpm'] is not None else None
        print(name)
        print('-'*len(name))
        print(f'Hover interpolated: {hover["current_A"]:.3f} A /motor, {hover["power_W"]:.2f} W/motor, {hover["rpm"]:.0f} rpm')
        print(f'Full manufacturer row: {full[0]:.0f}gf, {full[1]:.1f} A, {full[2]:.0f} W, max RPM NOT REPORTED')
        print('1) Hover/max thrust = {:.2f}% ({})'.format(100*thrust_ratio,'PASS' if thrust_ratio<=.35 else 'FAIL'))
        print('2) Hover throttle <60%: NOT VERIFIED (no measured throttle-duty curve).')
        print('   Hover RPM / last reported 1100gf RPM = {:.1f}% — NOT the throttle command'.format(100*rpm_proxy))
        print('3) ESC >=1.2 x full motor A: {:.1f}A required; GEPRC 60A = {}; MicoAir 50A = {}'.format(esc_required,'PASS' if GEPRC_ESC_A>=esc_required else 'FAIL','PASS' if AMAZON_ESC_A>=esc_required else 'FAIL'))
        print('4) Battery 6Ah x 100C (advertised) >=4 x full current: {:.0f}A vs {:.0f}A = PASS on paper ONLY'.format(BATTERY_AH*BATTERY_C_ADVERTISED,4*full[1]))
        print('5) Hover time: {:.1f}min ideal 80% energy + 10W auxiliary; {:.1f}min with 20% power penalty'.format(ideal_time,margin_time))
        print('   Torque: motor Kt={:.5f}Nm/A, at 1100gf Q~{:.4f}Nm, Q/T~{:.1f}mm — LOSS-IGNORING proxy, not measured torque'.format(coeff['motor_Kt_Nm_per_A'],coeff['Q_proxy_Nm_at_1100gf'],coeff['Q_over_T_proxy_mm']))
        print('   kT~{:.3e} N*s2/rad2; kQ proxy~{:.3e} Nm*s2/rad2 from 1100gf row'.format(coeff['kT_N_s2_per_rad2'],coeff['kQ_PROXY_Nm_s2_per_rad2']))
        print()
    print('CHECKS BEFORE ORDERING OR FLIGHT:')
    print('- Battery EC5 plug and wiring NOT validated at 192A worst-case; select tested power path.')
    print('- Battery, actual mass, and frame/CAD mounting + prop clearance must be measured.')
    print('- Full throttle motor RPM, true hover throttle duty, shaft torque & flight time need bench/flight tests.')
    print('- Installer must verify exact brand, seller, stack harness, firmware and actual prices.')
    print('- Do not claim weatherproofing or full-throttle safety based on this calculation.')

if __name__ == '__main__':
    # Show the execution location first: it helps identify an old Windows copy
    # and ensures the user sees a message even if BOM loading fails.
    import sys
    import traceback

    print('MMAE 477 — Assignment 10: 7-inch propulsion calculations', flush=True)
    print('Partners: Emilio Villasenor and Veer Thakkar', flush=True)
    print('Running script:', Path(__file__).resolve(), flush=True)
    print('Standalone mode: all mass and propulsion inputs are defined inside this file.', flush=True)
    print('', flush=True)

    exit_code = 0
    try:
        run()
        print('\nCalculation completed successfully.', flush=True)
    except Exception:
        exit_code = 1
        print('\nERROR: The propulsion calculation could not finish.', flush=True)
        print('See the error below. No external files are needed.', flush=True)
        traceback.print_exc(file=sys.stdout)
    finally:
        sys.stdout.flush()
        try:
            input('\nPress Enter to close...')
        except EOFError:
            # Headless testing / redirected standard input.
            pass
    raise SystemExit(exit_code)
