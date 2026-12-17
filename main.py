"""32 road networks: multi-source Dijkstra, packed edges and heap.

Each map: N M S, S hub indices, M directed roads u v w. Answer per
map: reachable count and sum of shortest distances from nearest hub.
Edges pack as (v << 20) | w (w <= 10^6 < 2^20); heap entries pack as
(d << 13) | node (N <= 5000 < 8192), so comparisons are plain int
compares. Count and sum accumulate at settle time, with early exit
once every node is settled. Reads /input/<id>.in, writes
/output/<id>.out, one line per map.
"""

import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    t = nums[0]
    i = 1
    out = []
    for _ in range(t):
        n, m, s = nums[i], nums[i + 1], nums[i + 2]
        i += 3
        hubs = nums[i:i + s]
        i += s
        adj = [[] for _ in range(n)]
        end = i + 3 * m
        for u, v, w in zip(nums[i:end:3], nums[i + 1:end:3],
                           nums[i + 2:end:3]):
            adj[u].append((v << 20) | w)
        i = end
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                heap.append(h)
        # heap entries are d<<13|node; hubs all have d=0
        from heapq import heapify
        heapify(heap)
        count = 0
        total = 0
        while heap:
            packed = heappop(heap)
            d = packed >> 13
            u = packed & 8191
            if d != dist[u]:
                continue
            count += 1
            total += d
            if count == n:
                break
            for e in adj[u]:
                v = e >> 20
                nd = d + (e & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd << 13) | v)
        out.append(f"{count} {total}")
    return ("\n".join(out) + "\n").encode()


def main():
    argv = sys.argv
    if len(argv) > 2:
        in_dir, out_dir = argv[1], argv[2]
    else:
        in_dir, out_dir = "/input", "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    result = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "wb") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()
