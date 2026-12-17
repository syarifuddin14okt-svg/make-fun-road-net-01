# Multi-source Dijkstra over packed edges; fast int parsing, early stop.
# Clarity pass: distances and heap entries are packed ints throughout,
# so the hot loop avoids tuple allocation entirely.
import os
try:
    from _heapq import heappush, heappop
except ImportError:
    from heapq import heappush, heappop

in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(in_dir)[0]
with open(os.path.join(in_dir, name), "rb") as f:
    data = f.read()

# Parse all integers at once.  The C JSON scanner (with the separators
# turned into commas) is markedly faster than split+int; fall back to
# split+int if it is unavailable or rejects the layout.
try:
    from _json import make_scanner

    class _Ctx:
        pass

    _ctx = _Ctx()
    _ctx.object_hook = None
    _ctx.object_pairs_hook = None
    _ctx.parse_int = int
    _ctx.parse_float = float
    _ctx.parse_constant = None
    _ctx.strict = True
    _ctx.memo = {}
    _scan = make_scanner(_ctx)
    _text = data.translate(bytes.maketrans(b" \n", b",,")).decode()
    if _text.endswith(","):
        _text = _text[:-1]
    it = _scan("[" + _text + "]", 0)[0]
except Exception:
    it = list(map(int, data.split()))

idx = 1
ans = []
for _ in range(it[0]):
    n, m, s = it[idx], it[idx + 1], it[idx + 2]
    idx += 3
    hubs = it[idx:idx + s]
    idx += s
    # Edges packed as (v << 20) | w (v < 8192, w <= 10^6 < 2^20).
    if n <= 48 and m > 20 * n:
        # Tiny dense map: keep only the shortest of parallel roads.
        dedup = [dict() for _ in range(n)]
        for u, v, w in zip(it[idx:idx + 3 * m:3], it[idx + 1:idx + 3 * m:3],
                           it[idx + 2:idx + 3 * m:3]):
            if u != v:
                du = dedup[u]
                old = du.get(v)
                if old is None or w < old:
                    du[v] = w
        adj = [[(v << 20) | w for v, w in d.items()] for d in dedup]
    else:
        adj = [[] for _ in range(n)]
        for u, v, w in zip(it[idx:idx + 3 * m:3], it[idx + 1:idx + 3 * m:3],
                           it[idx + 2:idx + 3 * m:3]):
            if u != v:
                adj[u].append((v << 20) | w)
    idx += 3 * m
    dist = [1 << 62] * n
    heap = []
    for h in hubs:
        dist[h] = 0
        heap.append(h)  # heap entries packed as (dist << 13) | node
    cnt = 0
    total = 0
    while heap:
        e = heappop(heap)
        d = e >> 13
        u = e & 8191
        if d != dist[u]:
            continue
        cnt += 1
        total += d
        if cnt == n:
            break
        for e2 in adj[u]:
            v = e2 >> 20
            nd = d + (e2 & 1048575)
            if nd < dist[v]:
                dist[v] = nd
                heappush(heap, (nd << 13) | v)
    ans.append(str(cnt) + " " + str(total))

# One "count total" line per network, trailing newline included.
with open(os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out"), "w") as f:
    f.write("\n".join(ans) + "\n")
