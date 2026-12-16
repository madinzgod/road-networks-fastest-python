import os
from heapq import heappush, heappop


def solve(data):
    it = iter(data.split())
    t = int(next(it))
    out = []
    for _ in range(t):
        n = int(next(it)); m = int(next(it)); s = int(next(it))
        hubs = [int(next(it)) for _ in range(s)]
        adj = [[] for _ in range(n)]
        for _ in range(m):
            u = int(next(it)); v = int(next(it)); w = int(next(it))
            adj[u].append((v, w))
        dist = [None] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heappush(heap, (0, h))
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if dist[v] is None or nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        reach = [d for d in dist if d is not None]
        out.append(f"{len(reach)} {sum(reach)}")
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
