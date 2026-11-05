"""Assignment 10 - 6S quadcopter propulsion chain. Stdlib only.

All reported numbers are an engineering PRELIMINARY estimate, not flight test.

Sources (URLs), rechecked 2026-11-05:
Motor maker: https://darwinfpv.com/products/darwinfpv-2307-5-v3-seawater-brushless-motor
Motor test (manufacturer table reproduced by third party): https://dronemotors.la/motors/darwinfpv-seawater-v3-2307-5
Battery CNHL: https://chinahobbyline.com/collections/lipo-battery-for-tfl-zonda-1133/products/cnhl-gplus-series-5000mah-22-2v-6s-70c-lipo-battery-with-xt90-plug?variant=42646848274646
XT90H ratings: https://shop.smc-powers.com/XT90H.html
Prop caveat: selected MCK V2 variant is not explicitly verified identical to test prop
ESC SpeedyBee: https://www.speedybee.com/speedybee-f405-v5-55a-stack/
Prop geometry Gemfan: https://www.gemfanhobby.com/hurricane-51466-v2-pc-3-blade.html

The manufacturer data below are for 1960KV SeaWater V3 and Gemfan 51466
at 24V; all test table thrusts are gram-force (gf).
Bench RPM is measured, not proportional to ESC throttle %.
An electrical-power-derived torque coefficient is only an UPPER BOUND
on aerodynamic C_Q, since motor+ESC inefficiencies are unknown.
The 70C=350A pack rating is ADVERTISED rather than independently tested.
It clears the course nominal battery-current calculation but the XT90H
connector/pigtail is only rated to 90A by a distributor. Electrical path
and sealed-enclosure thermal performance fail or remain unverified.
"""
import csv, math
from pathlib import Path

# throttle %, measured motor rotor RPM, battery current A, thrust gf at 24V
BENCH = [
 (10,5000,0.3,45), (20,9000,1.1,151), (30,12900,2.8,327),
 (40,16400,5.3,533), (50,19100,8.4,765), (60,22200,13.1,1013),
 (70,24900,19.6,1298), (80,27100,25.9,1581),
 (90,28700,33.7,1815), (100,31200,43.2,2090)
]
MOTORS=4
BATTERY_CAPACITY_AH=5.0
USABLE_FRACTION=0.80   # planning assumption: reserve 20%
BATTERY_NOMINAL_V=22.2
BENCH_V=24.0
BATTERY_ADVERTISED_C=70 # CNHL pack claim, NOT independently validated
CONNECTOR_RATED_A=90 # AMASS XT90H rating (vendor-dependent/test-dependent)
ESC_CONTINUOUS_A=55
ELECTRONICS_AVG_A=1.2 # PLACEHOLDER, includes FC and later payload
PROP_DIAMETER_M=0.1318 # manufacturer states 131.8 mm
AIR_DENSITY=1.225 # kg/m3, ISA sea-level placeholder
# Aircraft mass is read from the BOM TOTAL row; update BOM after CAD/weighing.
with (Path(__file__).parent/'bom.csv').open(newline='') as _f:
    _rows=list(csv.DictReader(_f))
MASS_G=float([r['mass_g_each'] for r in _rows if r['section']=='TOTAL'][0])
ASSUMED_SHAFT_EFFICIENCY=0.80 # NOT measured; only for illustrative Cq estimate

def interp(x, index):
    for lo,hi in zip(BENCH[:-1], BENCH[1:]):
        a,b=lo[index],hi[index]
        if a<=x<=b:
            frac=(x-a)/(b-a)
            return tuple(lo[j]+frac*(hi[j]-lo[j]) for j in range(4))
    raise ValueError('Requested thrust not bracketed by manufacturer data.')

def coeffs(point):
    throttle,rpm,current,thrust_gf=point
    n=rpm/60 # turns per second
    thrust_N=thrust_gf*0.00980665
    Ct=thrust_N/(AIR_DENSITY*n*n*PROP_DIAMETER_M**4)
    Pin=BENCH_V*current
    # Cq_upper = Cp_electric/(2*pi). True CQ needs SHAFt POWER and efficiency.
    Cq_upper=Pin/(2*math.pi*AIR_DENSITY*n**3*PROP_DIAMETER_M**5)
    return Ct,Cq_upper

def main():
    hover_per_motor=MASS_G/MOTORS
    hover=interp(hover_per_motor,3)
    throttle,rpm,current,thr=hover
    Ct,Cq_upper=coeffs(hover)
    full=BENCH[-1]
    ctf,cqf=coeffs(full)
    Itot_hover=MOTORS*current+ELECTRONICS_AVG_A
    t_min=60*BATTERY_CAPACITY_AH*USABLE_FRACTION/Itot_hover
    # Alternative energy-balance interpretation. This explicitly compares 24V bench
    # motor wattage with a 22.2V nominal LiPo energy budget; motor current at
    # nominal voltage is not known, so DO NOT treat either as a flight forecast.
    bench_based_power_W=MOTORS*current*BENCH_V + ELECTRONICS_AVG_A*BATTERY_NOMINAL_V
    nominal_usable_energy_Wh=BATTERY_CAPACITY_AH*BATTERY_NOMINAL_V*USABLE_FRACTION
    energy_based_time_min=60*nominal_usable_energy_Wh/bench_based_power_W
    full_current=MOTORS*full[2]
    advertised_limit=BATTERY_CAPACITY_AH*BATTERY_ADVERTISED_C
    print('PRELIMINARY propulsion chain; dry static 24V bench curve:')
    for title,value,unit in [
      ('Installed mass incl later (ESTIMATE)',MASS_G,'g'),
      ('Hover thrust needed / motor',hover_per_motor,'gf'),
      ('Max tested thrust / motor',full[3],'gf'),
      ('Static thrust margin ratio',full[3]/hover_per_motor,'x'),
      ('Hover ESC throttle (interpolated)',throttle,'%'),
      ('Hover motor RPM (interpolated)',rpm,'rpm'),
      ('Hover current / motor (interpolated)',current,'A'),
      ('Total current at hover incl electronics',Itot_hover,'A'),
      ('Ideal 80%-capacity time by amp-hours, DRY',t_min,'minutes'),
      ('Sensitivity: usable 22.2V Wh / 24V bench watts',energy_based_time_min,'minutes'),
      ('20 min allowed total average current',60*BATTERY_CAPACITY_AH*.8/20,'A'),
      ('Max current / motor',full[2],'A'),
      ('1.2 * max motor current',1.2*full[2],'A'),
      ('ESC rated current/channel',ESC_CONTINUOUS_A,'A'),
      ('Full-throttle 4-motor current',full_current,'A'),
      ('Battery 70C advertised limit (UNVALIDATED)',advertised_limit,'A'),
      ('XT90H connector published rated current',CONNECTOR_RATED_A,'A'),
      ('CT estimated near hover',Ct,''),
      ('CQ UPPER BOUND near hover from VI',Cq_upper,''),
      ('CQ illustrative with eta=0.80 at hover',Cq_upper*ASSUMED_SHAFT_EFFICIENCY,''),
      ('CT estimated at max thrust',ctf,''),
      ('CQ UPPER BOUND at max from VI',cqf,''),
      ('CQ illustrative with eta=0.80 at max',cqf*ASSUMED_SHAFT_EFFICIENCY,''),
    ]: print(f'{title:45s} : {value:9.3f} {unit}')
    print('\nPASS: ESC >= 1.2 x motor max current:',ESC_CONTINUOUS_A>=1.2*full[2])
    print('PASS ON PAPER: manufacturer ADVERTISED battery C rating >= 4-motor max:',advertised_limit>=full_current)
    print('FAIL for sustained 4-motor full draw: published XT90H rated current >= load:',CONNECTOR_RATED_A>=full_current)
    print('NOT VERIFIED: actual pack continuous capability and wire/connector thermal rise under load')
    print('UNVERIFIED: hover duty acceptability (lecture threshold not supplied)')
    print('UNVERIFIED: wet 20-minute endurance; even 24V-bench/22.2V-energy sensitivity is < 20 minutes')
    print('NOTE: hover-time models have different voltage reference points; neither predicts actual 6S in-flight current.')
    print('WARNING: bench is 24V, actual battery spans 25.2V to below nominal; ESC/connector current depends on prop and conditions.')
    print('WARNING: propeller 51466 V2 MCK differs in designation from the bench 51466; matching performance unverified.')
    print('CAUTION: CT is derived from real RPM/thrust, CQ is only an upper bound from ELECTRICAL input power.')

    with (Path(__file__).parent/'propulsion_results.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['metric','value','units','status_or_note'])
        for name,val,unit,note in [
         ('all_up_mass',MASS_G,'g','estimate including later components'),
         ('thrust_hover_per_motor',hover_per_motor,'gf','mass / 4'),
         ('thrust_max_per_motor',full[3],'gf','vendor 24V bench'),
         ('hover_duty_cycle',throttle/100,'fraction','interpolated ESC throttle command'),
         ('hover_current_total',Itot_hover,'A','electronics current is assumption'),
         ('hover_time_dry_ideal_Ah_based',t_min,'min','24V bench current applied to nominal Ah; voltage dependence unknown'),
         ('hover_time_dry_ideal_Wh_sensitivity',energy_based_time_min,'min','80% nominal 22.2V energy divided by 24V bench motor watts + electronics'),
         ('hover_estimated_electrical_power_24V_bench',bench_based_power_W,'W','bench motor watts plus nominal 22.2V electronics assumed; not battery-realistic model'),
         ('max_motor_current',full[2],'A','24V bench'),
         ('esc_required_1p2x',1.2*full[2],'A','lecture requirement'),
         ('esc_continuous',ESC_CONTINUOUS_A,'A','55A per channel'),
         ('full_motor_current_4x',full_current,'A','maximum bench sum at 24V, not routine current'),
         ('battery_advertised_limit',advertised_limit,'A','70C manufacturer marketing claim; passes on paper'),
         ('xt90h_published_rated_current',CONNECTOR_RATED_A,'A','published 90A rating: less than full bench max'),
         ('battery_pack_requirement_advertised_pass',int(advertised_limit>=full_current),'bool','advertised C only, not power-path qualification'),
         ('connector_sustained_max_requirement_pass',int(CONNECTOR_RATED_A>=full_current),'bool','fails against 90A published rated current'),
         ('ESC_rating_pass',int(ESC_CONTINUOUS_A>=1.2*full[2]),'bool','requires validation of thermal enclosure performance'),
         ('20min_target_avg_current_max',60*BATTERY_CAPACITY_AH*USABLE_FRACTION/20,'A','80% nominal capacity assumption'),
         ('ideal_time_at_plus10pct_hover_current',t_min/1.10,'min','illustrative +10% total draw, not rain forecast'),
         ('ideal_time_at_plus20pct_hover_current',t_min/1.20,'min','illustrative +20% total draw, not rain forecast'),
         ('Ct_hover',Ct,'dimensionless','measured thrust / interpolated RPM'),
         ('Cq_upper_hover',Cq_upper,'dimensionless','upper bound; electric input instead of shaft power'),
         ('Cq_est_hover_eta_0p8',Cq_upper*ASSUMED_SHAFT_EFFICIENCY,'dimensionless','UNVALIDATED proxy from 80% shaft efficiency assumption')]:
            w.writerow([name,f'{val:.6f}',unit,note])

if __name__=='__main__': main()

input("\nPress Enter to exit...")
