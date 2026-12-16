import os
from _heapq import heappush, heappop
from _json import make_scanner

INF = 1 << 62
TBL = bytes.maketrans(b" \n", b",,")


class _Ctx:
    object_hook = None
    parse_int = int
    parse_float = float
    parse_constant = float
    strict = True
    object_pairs_hook = None
    memo = {}


_scan = make_scanner(_Ctx())


def solve(data):
    # The input is plain decimal integers separated by single spaces and
    # newlines, so it becomes a JSON array by swapping separators for
    # commas; the C scanner then parses every integer in one pass.
    a = _scan((b"[" + data.translate(TBL) + b"0]").decode(), 0)[0]
    it = iter(a)
    t = next(it)
    out = []
    push = heappush
    pop = heappop
    for _ in range(t):
        n = next(it); m = next(it); s = next(it)
        hubs = [next(it) for _ in range(s)]
        adj = [[] for _ in range(n)]
        for _, u, v, w in zip(range(m), it, it, it):
            adj[u].append((v << 20) | w)
        dist = [INF] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            push(heap, h)
        count = 0
        total = 0
        while heap:
            key = pop(heap)
            d = key >> 13
            u = key & 8191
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
                    push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")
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
