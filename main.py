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
    out = []
    push = heappush
    pop = heappop
    i = 1
    for _ in range(a[0]):
        n = a[i]; m = a[i + 1]; s = a[i + 2]
        hubs = a[i + 3:i + 3 + s]
        i += 3 + s
        seg = a[i:i + 3 * m]
        i += 3 * m
        dist = [INF] * n
        count = 0
        total = 0
        if n <= 96 and m > 16 * n:
            # Dense small map: keep only the cheapest parallel road per
            # pair in a matrix, then settle by linear scan (no heap).
            best = [[INF] * n for _ in range(n)]
            it = iter(seg)
            for u, v, w in zip(it, it, it):
                if w < best[u][v]:
                    best[u][v] = w
            done = bytearray(n)
            for h in hubs:
                dist[h] = 0
            for _ in range(n):
                u = -1
                du = INF
                for j, dj in enumerate(dist):
                    if not done[j] and dj < du:
                        du = dj
                        u = j
                if u < 0:
                    break
                done[u] = 1
                count += 1
                total += du
                for v, w in enumerate(best[u]):
                    if w != INF:
                        nd = du + w
                        if nd < dist[v]:
                            dist[v] = nd
            out.append(f"{count} {total}")
            continue
        adj = [[] for _ in range(n)]
        it = iter(seg)
        for u, v, w in zip(it, it, it):
            adj[u].append((v << 20) | w)
        # Tiny road lengths (sampled, then confirmed over the whole map)
        # allow Dial's circular bucket queue instead of a heap: every
        # tentative distance lies within max_w of the settled frontier.
        mw = max(seg[2:194:3]) if m else 0
        if mw <= 8 and m > 64:
            mw = max(seg[2::3])
        if mw <= 8:
            size = mw + 1
            buckets = [[] for _ in range(size)]
            for h in hubs:
                dist[h] = 0
                buckets[0].append(h)
            d = 0
            pending = s
            while pending:
                b = buckets[d % size]
                while b:
                    u = b.pop()
                    pending -= 1
                    if dist[u] != d:
                        continue
                    count += 1
                    total += d
                    if count == n:
                        pending = 0
                        break
                    for e in adj[u]:
                        v = e >> 20
                        nd = d + (e & 1048575)
                        if nd < dist[v]:
                            dist[v] = nd
                            buckets[nd % size].append(v)
                            pending += 1
                d += 1
        else:
            heap = []
            for h in hubs:
                dist[h] = 0
                push(heap, h)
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
