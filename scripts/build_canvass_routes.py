"""Plan walking routes for the Nutley door-to-door drop.

Reads docs/canvass/nutley.json (from build_canvass_data.py) and writes
docs/canvass/routes.json:

1. Builds a walkable street graph from the road centerlines (no Parkway,
   Route 21 or ramps).
2. Attaches every house to the block (road segment) it fronts.
   - Quiet streets: one "task" per block, both sides done in one pass (zigzag).
   - Busy county roads: one task per side, so you never cross traffic per house.
3. Splits the town into compact turfs of ~TARGET houses (about 2 hours each)
   by recursive weighted bisection.
4. Orders each turf's blocks into one continuous walk: greedy nearest-block
   using true walking distance on the street graph, tried from several
   starting corners, keeping the shortest.
5. Numbers turfs so each starts near where the previous one ended.
"""
import heapq
import json
import math
import os
from collections import defaultdict

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "docs", "canvass", "nutley.json")
OUT = os.path.join(HERE, "..", "docs", "canvass", "routes.json")

TARGET = 150            # houses per route (~2 h at the rates below)
SEC_PER_HOUSE = 30      # walk up the path, drop the paper, walk back
WALK_MPS = 1.3          # ~3 mph between houses
BUSY = {"S1200"}        # county roads: do one side, then the other
NOT_WALKABLE = {"S1100", "S1630", "99999"}
NOT_WALKABLE_NAMES = {"Mccarter Hwy"}

LAT0 = 40.82
MX = 111320 * math.cos(math.radians(LAT0))
MY = 111320


def xy(p):
    return (p[0] * MX, p[1] * MY)


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def main():
    d = json.load(open(DATA))
    streets, houses = d["streets"], d["houses"]

    # ---------- graph ----------
    node_id, nodes = {}, []

    def nid(p):
        k = (round(p[0], 5), round(p[1], 5))
        if k not in node_id:
            node_id[k] = len(nodes)
            nodes.append(xy(p))
        return node_id[k]

    edges = []  # dict(u, v, pts(xy), geo(lonlat), length, street, busy)
    adj = defaultdict(list)
    for sidx, name, path, cls in d["roads"]:
        if cls in NOT_WALKABLE or name in NOT_WALKABLE_NAMES or len(path) < 2:
            continue
        pts = [xy(p) for p in path]
        length = sum(dist(a, b) for a, b in zip(pts, pts[1:]))
        if length < 1:
            continue
        u, v = nid(path[0]), nid(path[-1])
        e = len(edges)
        edges.append(dict(u=u, v=v, pts=pts, geo=path, len=length, street=sidx, busy=cls in BUSY))
        adj[u].append((v, length, e))
        adj[v].append((u, length, e))

    # ---------- attach houses to blocks ----------
    G = 60.0
    seg_grid = defaultdict(list)
    for ei, e in enumerate(edges):
        acc = 0.0
        for k, (a, b) in enumerate(zip(e["pts"], e["pts"][1:])):
            L = dist(a, b)
            for t in range(0, int(L // G) + 2):
                f = min(1.0, t * G / L) if L else 0
                px, py = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
                seg_grid[(int(px // G), int(py // G))].append((ei, k, acc))
            acc += L

    def project(p, ei, k, acc):
        a, b = edges[ei]["pts"][k], edges[ei]["pts"][k + 1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L2 = dx * dx + dy * dy or 1e-9
        t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2))
        qx, qy = a[0] + t * dx, a[1] + t * dy
        side = 1 if dx * (p[1] - a[1]) - dy * (p[0] - a[0]) > 0 else -1
        return math.hypot(p[0] - qx, p[1] - qy), acc + t * math.sqrt(L2), side

    tasks = {}  # (edge, side) -> list of (t, house index)
    far = 0
    for hi, h in enumerate(houses):
        p = xy((h[2], h[3]))
        gx, gy = int(p[0] // G), int(p[1] // G)
        best_same, best_any = None, None
        for r in (2, 4):
            cand = set()
            for x in range(gx - r, gx + r + 1):
                for y in range(gy - r, gy + r + 1):
                    cand.update(seg_grid.get((x, y), ()))
            for ei, k, acc in cand:
                dd, t, side = project(p, ei, k, acc)
                item = (dd, ei, t, side)
                if best_any is None or dd < best_any[0]:
                    best_any = item
                if edges[ei]["street"] == h[0] and (best_same is None or dd < best_same[0]):
                    best_same = item
            if best_same or (best_any and r == 4):
                break
        pick = best_same if best_same and best_same[0] < 160 else best_any
        if pick is None:  # far from any road: brute-force the nearest block
            far += 1
            pick = min((project(p, ei, k, acc) + (ei,)
                        for ei, e in enumerate(edges)
                        for k, acc in zip(range(len(e["pts"]) - 1),
                                          [sum(dist(a, b) for a, b in zip(e["pts"][:j + 1], e["pts"][1:j + 1])) for j in range(len(e["pts"]) - 1)])),
                       key=lambda r: r[0])
            pick = (pick[0], pick[3], pick[1], pick[2])
        _, ei, t, side = pick
        key = (ei, side if edges[ei]["busy"] else 0)
        tasks.setdefault(key, []).append((t, hi))

    task_list = []
    for (ei, side), hs in tasks.items():
        hs.sort()
        pts = [xy((houses[i][2], houses[i][3])) for _, i in hs]
        w = sum(1 for _, i in hs if houses[i][4] != "c") + 0.3 * sum(1 for _, i in hs if houses[i][4] == "c")
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        task_list.append(dict(e=ei, side=side, houses=[i for _, i in hs], w=w, c=(cx, cy)))

    # ---------- split into turfs ----------
    def split(ts, k):
        if k <= 1:
            return [ts]
        xs = [t["c"][0] for t in ts]
        ys = [t["c"][1] for t in ts]
        axis = 0 if (max(xs) - min(xs)) > (max(ys) - min(ys)) else 1
        ts = sorted(ts, key=lambda t: t["c"][axis])
        k1 = k // 2
        goal = sum(t["w"] for t in ts) * k1 / k
        acc, cut = 0.0, 0
        for i, t in enumerate(ts):
            if acc + t["w"] / 2 > goal:
                break
            acc += t["w"]
            cut = i + 1
        cut = max(1, min(len(ts) - 1, cut))
        return split(ts[:cut], k1) + split(ts[cut:], k - k1)

    total_w = sum(t["w"] for t in task_list)
    turfs = split(task_list, max(1, round(total_w / TARGET)))

    # ---------- route within a turf ----------
    def dijkstra(src, allowed):
        dd = {src: 0.0}
        prev = {}
        pq = [(0.0, src)]
        while pq:
            du, u = heapq.heappop(pq)
            if du > dd.get(u, 1e18):
                continue
            for v, w, e in adj[u]:
                if v not in allowed:
                    continue
                nd = du + w
                if nd < dd.get(v, 1e18):
                    dd[v] = nd
                    prev[v] = (u, e)
                    heapq.heappush(pq, (nd, v))
        return dd, prev

    def edge_geo(e, frm):
        g = edges[e]["geo"]
        return g if edges[e]["u"] == frm else g[::-1]

    def route(ts):
        # allow walking anywhere within ~400 m of the turf
        tx = [t["c"][0] for t in ts]
        ty = [t["c"][1] for t in ts]
        x0, x1, y0, y1 = min(tx) - 400, max(tx) + 400, min(ty) - 400, max(ty) + 400
        allowed = {i for i, n in enumerate(nodes) if x0 <= n[0] <= x1 and y0 <= n[1] <= y1}
        for t in ts:
            allowed.add(edges[t["e"]]["u"])
            allowed.add(edges[t["e"]]["v"])
        cache = {}

        def sp(src):
            if src not in cache:
                cache[src] = dijkstra(src, allowed)
            return cache[src]

        cx, cy = sum(tx) / len(tx), sum(ty) / len(ty)
        ends = sorted({edges[t["e"]][k] for t in ts for k in ("u", "v")},
                      key=lambda n: -dist(nodes[n], (cx, cy)))
        ends_of = [(edges[t["e"]]["u"], edges[t["e"]]["v"]) for t in ts]

        def D(x, y):
            dd = sp(x)[0]
            return dd[y] if y in dd else dist(nodes[x], nodes[y]) * 1.5

        def orient(order):
            """Best direction for each block given the order (DP). Returns (cost, dirs)."""
            f = [0.0, 0.0]
            back = []
            for k in range(1, len(order)):
                pu, pv = ends_of[order[k - 1]]
                u, v = ends_of[order[k]]
                exits = (pv, pu)          # dir 0: walk u->v, exit at v
                entries = (u, v)
                g, bk = [0.0, 0.0], [0, 0]
                for o in (0, 1):
                    c0 = f[0] + D(exits[0], entries[o])
                    c1 = f[1] + D(exits[1], entries[o])
                    g[o], bk[o] = (c0, 0) if c0 <= c1 else (c1, 1)
                back.append(bk)
                f = g
            o = 0 if f[0] <= f[1] else 1
            cost = f[o]
            dirs = [o]
            for bk in reversed(back):
                o = bk[o]
                dirs.append(o)
            return cost, dirs[::-1]

        # greedy start from several corners, then improve the order by local search
        best = None
        for start in ends[:6]:
            left, cur, order = set(range(len(ts))), start, []
            while left:
                j = min(left, key=lambda j: min(D(cur, ends_of[j][0]), D(cur, ends_of[j][1])))
                u, v = ends_of[j]
                cur = v if D(cur, u) <= D(cur, v) else u
                order.append(j)
                left.remove(j)
            c = orient(order)[0]
            if best is None or c < best[0]:
                best = (c, order)
        cost, order = best
        improved = True
        while improved:
            improved = False
            n = len(order)
            for i in range(n - 1):            # 2-opt: reverse a stretch
                for k in range(i + 1, n):
                    cand = order[:i] + order[i:k + 1][::-1] + order[k + 1:]
                    c = orient(cand)[0]
                    if c < cost - 0.5:
                        cost, order, improved = c, cand, True
            for size in (1, 2, 3):            # or-opt: move a run of blocks
                for i in range(n - size + 1):
                    seg = order[i:i + size]
                    rest = order[:i] + order[i + size:]
                    for k in range(len(rest) + 1):
                        if k == i:
                            continue
                        cand = rest[:k] + seg + rest[k:]
                        c = orient(cand)[0]
                        if c < cost - 0.5:
                            cost, order, improved = c, cand, True
                            break
        _, dirs = orient(order)
        plan, cur = [], None
        for j, o in zip(order, dirs):
            u, v = ends_of[j]
            a, b = (u, v) if o == 0 else (v, u)
            plan.append((cur if cur is not None else a, a, j, b))
            cur = b
        total = cost + sum(edges[t["e"]]["len"] for t in ts)
        geo, order = [], []
        for cur, a, j, b in plan:
            dd, prev = sp(cur)
            hop, n = [], a
            if a in dd:
                while n != cur:
                    pn, e = prev[n]
                    hop.append((e, pn))
                    n = pn
                for e, frm in reversed(hop):
                    geo.extend(edge_geo(e, frm))
            else:
                geo.append(edges[ts[j]["e"]]["geo"][0 if edges[ts[j]["e"]]["u"] == a else -1])
            t = ts[j]
            geo.extend(edge_geo(t["e"], a))
            hs = t["houses"] if edges[t["e"]]["u"] == a else t["houses"][::-1]
            order.extend(hs)
        # drop duplicate consecutive points, round
        clean = []
        for p in geo:
            q = [round(p[0], 5), round(p[1], 5)]
            if not clean or clean[-1] != q:
                clean.append(q)
        need = sum(edges[t["e"]]["len"] for t in ts)
        return dict(houses=order, path=clean, meters=round(total), need=need)

    routes = [route(ts) for ts in turfs]

    # ---------- number routes: chain from the north end ----------
    for r in routes:
        pts = [xy((houses[i][2], houses[i][3])) for i in r["houses"]]
        r["_c"] = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
        r["_s"], r["_e"] = xy(r["path"][0]), xy(r["path"][-1])
    left = routes[:]
    cur = max(left, key=lambda r: r["_c"][1])
    ordered = []
    while left:
        left.remove(cur)
        ordered.append(cur)
        if left:
            cur = min(left, key=lambda r: dist(r["_c"], cur["_c"]))
    out = []
    for n, r in enumerate(ordered, 1):
        sts = defaultdict(int)
        for i in r["houses"]:
            sts[streets[houses[i][0]]] += 1
        main_streets = [s for s, _ in sorted(sts.items(), key=lambda kv: -kv[1])[:3]]
        n_res = sum(1 for i in r["houses"] if houses[i][4] != "c")
        mins = round((n_res * SEC_PER_HOUSE + r["meters"] / WALK_MPS) / 60)
        out.append(dict(n=n, houses=r["houses"], path=r["path"], meters=r["meters"], minutes=mins,
                        streets=main_streets))
    json.dump({"routes": out, "sec_per_house": SEC_PER_HOUSE, "walk_mps": WALK_MPS},
              open(OUT, "w"), separators=(",", ":"))

    need = sum(r["need"] for r in routes)
    print(f"street length that must be walked: {need/1000:.0f} km; extra walking between blocks: {(sum(r['meters'] for r in routes)-need)/1000:.0f} km")
    km = sum(r["meters"] for r in out) / 1000
    hrs = sum(r["minutes"] for r in out) / 60
    sizes = sorted(len(r["houses"]) for r in out)
    times = sorted(r["minutes"] for r in out)
    print(f"graph nodes={len(nodes)} edges={len(edges)} tasks={len(task_list)} unattached={far}")
    print(f"routes={len(out)} houses/route min={sizes[0]} median={sizes[len(sizes)//2]} max={sizes[-1]}")
    print(f"minutes/route min={times[0]} median={times[len(times)//2]} max={times[-1]}")
    print(f"total walk {km:.0f} km, ~{hrs:.0f} hours -> {os.path.relpath(OUT)} ({os.path.getsize(OUT)//1024} KB)")


if __name__ == "__main__":
    main()
