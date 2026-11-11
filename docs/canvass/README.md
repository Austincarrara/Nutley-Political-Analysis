# Nutley Door Drop

A phone web app for dropping a paper at every house in Nutley, NJ.

- **Big counter**: houses left, delivered, and percent done.
- **2D map**: one square per address. Gray = to do, orange = walked past, green = delivered.
- **Tap: House**: tap a square to mark it delivered, and tap again to unmark it. Every action has Undo.
- **Tap: Street**: tap a house or a road to open that street, then "Mark all N delivered" or "Clear street".
- **GPS** (arrow button): shows where you are and draws your trail. Houses within about 28 m of you turn orange, and you confirm them with one tap.
- **Streets list**: every street with how many houses are left. You can filter it (not finished, started, finished), sort it by most left, and search it.
- Progress is saved in the phone's browser. Use **Save backup** now and then.

## Open it on your phone

The app needs to be served over HTTPS for location to work. GitHub Pages does that:
Settings → Pages → Source "Deploy from a branch" → choose the branch and the `/docs` folder.
The app is then at `https://<user>.github.io/<repo>/canvass/`.

## Data

`nutley.json` is built by `scripts/build_canvass_data.py` from public NJ Office of GIS layers:

- tax parcels: class 2 (1–4 family homes), 4C (apartment buildings), and 4A (commercial, off by default)
- NG911 road centerlines
- the township boundary

Condo units at one address are combined into one stop. No owner names or property values are stored.
That gives 7,813 homes, 88 apartment or condo buildings, and 402 commercial lots.

## Walking routes

`routes.json` is built by `scripts/build_canvass_routes.py` (run it after `build_canvass_data.py`).
It splits Nutley into 53 walks of about 150 houses, which is roughly 2 hours at 30 seconds per house plus walking at 3 mph.
Each walk is ordered to keep doubling back to a minimum:
- Quiet streets: zigzag and cover both sides in one pass.
- Busy county roads (Franklin, Centre, Passaic, Bloomfield, River Rd and others): one side out, the other side back.

All 53 walks add up to about 97 miles and 99 hours. Every house is in exactly one route.
In the app, tap **Routes**, pick one, and follow the pink line from START. **Show next house** jumps to the next undelivered house on the route.
