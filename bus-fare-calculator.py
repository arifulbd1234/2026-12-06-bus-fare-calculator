#!/usr/bin/env python3
"""
Bus Fare Calculator - Day 61 (2026-12-06)
Dhaka sohorer bus vara ber korar choto tool.

Ki kore:
- Durotto (km) ar proti-km vara diye ek dike / jawa-asha vara ber kore
- Dhaka-r porichito kichu route er anumanik durotto theke vara ber kore
- Mashik khoroch er hisab dey (office/school jawa-asha)
- Bus er dhoron onujayi vara tulona kore (Local / Sitting / AC)

Note: proti-km vara ar route er durotto anumanik — ashol vara
bus company / BRTA rate onujayi alada hote pare. Nijer elakar
vara janle --rate diye bodle nite paro.
"""

import argparse
import sys

# Anumanik proti-km vara (taka) — bodlano jay
DEFAULT_RATE_PER_KM = 2.45
MINIMUM_FARE = 10.0

# Dhaka-r kichu porichito route: (shuru, shesh, anumanik km)
ROUTES = [
    ("Mirpur 10", "Motijheel", 12.0),
    ("Uttara", "Motijheel", 18.0),
    ("Mirpur 10", "Uttara", 14.0),
    ("Dhanmondi", "Gulshan", 9.0),
    ("Mohammadpur", "Motijheel", 8.0),
    ("Bashundhara", "Farmgate", 12.0),
    ("Gazipur", "Motijheel", 28.0),
    ("Narayanganj", "Gulshan", 20.0),
]

# Bus er dhoron onujayi vara gunok (local = ashol rate)
BUS_TYPES = {
    "local": ("Local bus", 1.0),
    "sitting": ("Sitting service", 1.3),
    "ac": ("AC bus", 2.0),
}


def one_way_fare(km, rate_per_km=DEFAULT_RATE_PER_KM, multiplier=1.0):
    """Ek diker vara: durotto x rate, tobe sorbonimno vara er kom na."""
    if km <= 0:
        raise ValueError("Durotto 0 er beshi hote hobe.")
    if rate_per_km <= 0:
        raise ValueError("Proti-km vara 0 er beshi hote hobe.")
    fare = km * rate_per_km * multiplier
    return max(round(fare, 2), MINIMUM_FARE)


def round_trip_fare(km, rate_per_km=DEFAULT_RATE_PER_KM, multiplier=1.0):
    """Jawa-asha vara = ek diker vara x 2."""
    return round(one_way_fare(km, rate_per_km, multiplier) * 2, 2)


def monthly_cost(km, days_per_month=22, rate_per_km=DEFAULT_RATE_PER_KM,
                 multiplier=1.0):
    """Mashe jawa-asha korle mot khoroch."""
    if days_per_month <= 0:
        raise ValueError("Mashe din 0 er beshi hote hobe.")
    return round(round_trip_fare(km, rate_per_km, multiplier) * days_per_month, 2)


def find_route(start, end):
    """Route khuje ber koro (durotto soho), na pele None."""
    s = start.strip().lower()
    e = end.strip().lower()
    for a, b, km in ROUTES:
        if (a.lower() == s and b.lower() == e) or (a.lower() == e and b.lower() == s):
            return (a, b, km)
    return None


def show_routes():
    print("\n--- Dhaka-r porichito route (anumanik durotto) ---")
    for i, (a, b, km) in enumerate(ROUTES, 1):
        fare = one_way_fare(km)
        print(f"{i}. {a} <-> {b}: {km:.0f} km, ek dike ~{fare:.0f} tk")
    print("Durotto ar vara anumanik — ashol vara alada hote pare.")


def compare_bus_types(km, rate_per_km=DEFAULT_RATE_PER_KM):
    print(f"\n--- {km} km er jonno bus er dhoron onujayi vara ---")
    for key, (label, mult) in BUS_TYPES.items():
        print(f"- {label}: ek dike {one_way_fare(km, rate_per_km, mult):.2f} tk, "
              f"jawa-asha {round_trip_fare(km, rate_per_km, mult):.2f} tk")


def run_tests():
    """Nijer test — --test dile cholbe."""
    ok = True

    def check(name, got, want):
        nonlocal ok
        good = abs(got - want) < 0.01
        print(f"{'✅' if good else '❌'} {name}: pelam {got}, chailam {want}")
        ok = ok and good

    check("10 km ek dike", one_way_fare(10), 24.5)
    check("10 km jawa-asha", round_trip_fare(10), 49.0)
    check("1 km sorbonimno vara", one_way_fare(1), 10.0)
    check("10 km masik (22 din)", monthly_cost(10), 1078.0)
    check("AC 10 km", one_way_fare(10, multiplier=2.0), 49.0)
    r = find_route("Mirpur 10", "Motijheel")
    print(f"{'✅' if r and r[2] == 12.0 else '❌'} Route khuje pawa: {r}")
    ok = ok and bool(r and r[2] == 12.0)
    r2 = find_route("Dhaka", "Chittagong")
    print(f"{'✅' if r2 is None else '❌'} Ojana route: {r2}")
    ok = ok and r2 is None
    try:
        one_way_fare(0)
        print("❌ 0 km te error asheni")
        ok = False
    except ValueError:
        print("✅ 0 km te ValueError thik ache")

    print("\n✅ Sob test pass!" if ok else "\n❌ Kichu test fail koreche!")
    return 0 if ok else 1


def interactive():
    print("=== Bus Fare Calculator ===")
    print("Dhaka sohorer bus vara ber koro — durotto dilei vara peye jaba.")
    print("Route list dekhte 'routes' likho, ber hote 'q' likho.")
    while True:
        raw = input("\nDurotto (km) dao, ba 'routes' / 'q': ").strip().lower()
        if raw in ("q", "quit", "exit"):
            print("Dhonnobad! Nirapode jatra koro.")
            return
        if raw == "routes":
            show_routes()
            continue
        try:
            km = float(raw)
            fare = one_way_fare(km)
            print(f"Ek dike vara: {fare:.2f} tk")
            print(f"Jawa-asha vara: {round_trip_fare(km):.2f} tk")
            print(f"Masik khoroch (22 din jawa-asha): {monthly_cost(km):.2f} tk")
            compare_bus_types(km)
        except ValueError as e:
            print(f"Bhul input: {e} — shudhu songkha dao (jemon: 12)")


def main(argv=None):
    p = argparse.ArgumentParser(description="Bus Fare Calculator - Day 61")
    p.add_argument("--test", action="store_true", help="nijer test chalao")
    p.add_argument("--km", type=float, help="durotto (km)")
    p.add_argument("--rate", type=float, default=DEFAULT_RATE_PER_KM,
                   help=f"proti-km vara (default {DEFAULT_RATE_PER_KM} tk)")
    p.add_argument("--days", type=int, default=22,
                   help="mashe koto din jawa-asha (default 22)")
    p.add_argument("--route", nargs=2, metavar=("SHURU", "SHESH"),
                   help="porichito route er vara (jemon: --route 'Mirpur 10' Motijheel)")
    p.add_argument("--routes", action="store_true", help="route list dekhao")
    args = p.parse_args(argv)

    if args.test:
        return run_tests()
    if args.routes:
        show_routes()
        return 0
    if args.route:
        found = find_route(args.route[0], args.route[1])
        if not found:
            print("Ei route ta list e nai. --routes diye list dekho.")
            return 1
        a, b, km = found
        print(f"{a} <-> {b}: {km:.0f} km")
        print(f"Ek dike vara: {one_way_fare(km, args.rate):.2f} tk")
        print(f"Jawa-asha vara: {round_trip_fare(km, args.rate):.2f} tk")
        print(f"Masik khoroch ({args.days} din): "
              f"{monthly_cost(km, args.days, args.rate):.2f} tk")
        compare_bus_types(km, args.rate)
        return 0
    if args.km is not None:
        try:
            print(f"{args.km} km — ek dike: {one_way_fare(args.km, args.rate):.2f} tk")
            print(f"Jawa-asha: {round_trip_fare(args.km, args.rate):.2f} tk")
            print(f"Masik ({args.days} din): "
                  f"{monthly_cost(args.km, args.days, args.rate):.2f} tk")
        except ValueError as e:
            print(f"Bhul input: {e}")
            return 1
        return 0
    interactive()
    return 0


if __name__ == "__main__":
    sys.exit(main())
