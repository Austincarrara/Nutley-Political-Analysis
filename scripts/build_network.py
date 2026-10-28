"""Write data/network.json, the tie network shown in the page's connections map.

Usage: python3 -I scripts/build_network.py

Reads the curated, graded dataset in data/: entities.csv (people, offices, firms and bodies),
relationships.csv (each tie with its grade and the document behind it) and events.csv (dated events).
scripts/build_graph.py reads the result, drops the entities the page leaves out, and checks every
link's wording; the quotations shown with each link come from research/relationships-review.csv.
"""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(name):
    with open(os.path.join(ROOT, "data", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    network = dict(entities=read("entities.csv"), relationships=read("relationships.csv"), events=read("events.csv"))
    with open(os.path.join(ROOT, "data", "network.json"), "w", encoding="utf-8") as f:
        json.dump(network, f, indent=1, ensure_ascii=False)
    print(f"{len(network['entities'])} entities, {len(network['relationships'])} relationships, {len(network['events'])} events")


if __name__ == "__main__":
    main()
