"""Build availability.json (fully booked nights per room type) from Aetherion Bookings.

Input: a JSON file with a list of booking objects having at least room, cin, cout, status.
Rooms 1 and 3 are One-Bedroom Apartments ("apt"); rooms 2 and 4 are Deluxe Double ("deluxe").
Room 0 (parked) and cancelled bookings are ignored. Only dates are written: no guest data.
Usage: python3 scripts/gen_availability.py bookings.json YYYY-MM-DD availability.json
"""
import json, sys, datetime as D
TYPES = {"apt": [1, 3], "deluxe": [2, 4]}
rows = json.load(open(sys.argv[1]))
today = D.date.fromisoformat(sys.argv[2])
occ = {r: set() for r in (1, 2, 3, 4)}
for b in rows:
    if isinstance(b, dict) and "data" in b: b = b["data"]
    if b.get("status") == "cancelled" or b.get("room") not in occ: continue
    d, e = D.date.fromisoformat(b["cin"]), D.date.fromisoformat(b["cout"])
    while d < e:
        if d >= today: occ[b["room"]].add(d.isoformat())
        d += D.timedelta(1)
full = {t: sorted(set.intersection(*[occ[r] for r in rs])) for t, rs in TYPES.items()}
json.dump({"updated": sys.argv[2], "full": full}, open(sys.argv[3], "w"), separators=(",", ":"))
print({k: len(v) for k, v in full.items()})
