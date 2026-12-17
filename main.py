import os
try:
    from _heapq import heappush, heappop
except ImportError:
    from heapq import heappush, heappop

in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(in_dir)[0]
with open(os.path.join(in_dir, name), "rb") as f:
    it = list(map(int, f.read().split()))

idx = 1
ans = []
for _ in range(it[0]):
    n, m, s = it[idx], it[idx + 1], it[idx + 2]
    idx += 3
    hubs = it[idx:idx + s]
    idx += s
    adj = [[] for _ in range(n)]
    # Edges packed as (v << 20) | w (v < 8192, w <= 10^6 < 2^20).
    for u, v, w in zip(it[idx:idx + 3 * m:3], it[idx + 1:idx + 3 * m:3],
                       it[idx + 2:idx + 3 * m:3]):
        if u != v:
            adj[u].append((v << 20) | w)
    idx += 3 * m
    inf = 1 << 62
    dist = [inf] * n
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

with open(os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out"), "w") as f:
    f.write("\n".join(ans) + "\n")
