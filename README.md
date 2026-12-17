[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) [![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/syarifuddin14okt-svg/make-fun-road-net-01/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard) [![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/syarifuddin14okt-svg/make-fun-road-net-01/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

# 32 Road Networks: Fastest Python Shortest Paths

For each map, writes the number of nodes reachable from the dispatch
hubs and the sum of their shortest distances, reading `/input/<id>.in`
and writing `/output/<id>.out`.

## Approach

- Parse every integer at once with the C JSON scanner (separators
  turned into commas), falling back to `map(int, data.split())`.
- Tiny dense maps keep only the shortest of parallel roads.
- One multi-source Dijkstra per map (all hubs seeded at distance 0),
  so zero-length roads, parallel roads and self-loops need no special
  cases (self-loops are dropped while building the adjacency lists).
- Edges are packed into single ints `(v << 20) | w` and heap entries
  into `(dist << 13) | node`, avoiding tuple allocation/comparison.
- Stale heap entries are skipped by comparing against the settled
  distance array; the search stops once every node is settled.

## Complexity

O((N + M) log N) per map, O(N + M) memory.

## Run

    python3 main.py

(with the test file in `/input` and the answer written to `/output`.)
