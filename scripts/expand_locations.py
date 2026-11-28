"""Build local keyword variations: every service x every place.

Usage:
    python scripts/expand_locations.py clients/<slug>/client.yaml > clients/<slug>/local-seeds.csv

Reads core_services and target_location from client.yaml, and the place list
from config/locations.yaml. Output is a CSV of seed keywords the keyword agent
then checks for search volume.
"""
import csv
import pathlib
import sys

try:
    import yaml
except ImportError:  # tiny fallback so the script runs without PyYAML
    yaml = None

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load_yaml(path):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    if yaml:
        return yaml.safe_load(text)
    raise SystemExit("PyYAML is needed: pip install pyyaml")


def expand(services, places):
    rows = []
    for service in services:
        s = service.strip().lower()
        if not s:
            continue
        for place in places:
            p = place.strip()
            rows.append((s, p, f"{s} in {p.lower()}", "service in place"))
            rows.append((s, p, f"{s} {p.lower()}", "service place"))
            rows.append((s, p, f"best {s} in {p.lower()}", "best service in place"))
        rows.append((s, "", f"{s} near me", "near me"))
    seen, unique = set(), []
    for r in rows:
        if r[2] not in seen:
            seen.add(r[2])
            unique.append(r)
    return unique


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    client = load_yaml(sys.argv[1])
    groups = load_yaml(ROOT / "config" / "locations.yaml")
    loc = client.get("target_location") or {}
    places = []
    wanted = loc.get("groups") or ([loc["group"]] if loc.get("group") else [])
    for group in wanted:
        if group not in groups:
            raise SystemExit(f"Unknown location group '{group}'. Add it to config/locations.yaml")
        places += groups[group]["places"]
    places += loc.get("cities") or []
    places = list(dict.fromkeys(places))  # keep order, drop repeats
    services = (client.get("business") or {}).get("core_services") or []
    if not services or not places:
        raise SystemExit("client.yaml needs business.core_services and a target_location")
    w = csv.writer(sys.stdout)
    w.writerow(["service", "place", "keyword", "pattern"])
    w.writerows(expand(services, places))


if __name__ == "__main__":
    main()
