# Shortest Path Blitz: exact Dijkstra, once per distinct source.
#
# Strategy (the reference's, made fast):
#   * group queries by source; one Dijkstra per source, never one per query;
#   * dedupe identical (s, t) pairs (the repeated-pairs test asks 50k queries
#     over 25 pairs);
#   * stop a source's search the moment every target it was asked for is
#     settled (popped from the heap), never explore past the last target;
#   * s == t answers 0 with no search at all; with no edges every other
#     answer is -1.
# Weights are non-negative (0 allowed), so plain heapq Dijkstra is exact,
# including zero-weight cycles. Answers are arbitrary-size ints (up to
# ~1e16), so distances stay Python ints, never floats.
import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def solve() -> None:
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    in_file = next(iter(os.listdir(in_dir))) if os.path.isdir(in_dir) else None
    if in_file is None:
        return
    in_path = os.path.join(in_dir, in_file)
    case_id = os.path.splitext(in_file)[0]
    out_path = os.path.join(out_dir, case_id + '.out')

    with open(in_path, 'rb') as fh:
        data = fh.read()
    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group queries by source, deduped; s == t answered at once.
    answers = [-1] * q
    by_source = {}
    for qi in range(q):
        s = next(it)
        t = next(it)
        if s == t:
            answers[qi] = 0
        else:
            by_source.setdefault(s, {}).setdefault(t, []).append(qi)

    if not by_source:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, 'w') as fh:
            fh.write('\n'.join(map(str, answers)) + '\n')
        return

    heappush_local = heappush
    heappop_local = heappop

    for s, targets in by_source.items():
        # Dijkstra from s; stop once every target is settled.
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        remaining = set(targets)
        settled = {}
        while heap and remaining:
            d, u = heappop_local(heap)
            if d != dist[u]:
                continue
            if u in remaining:
                remaining.discard(u)
                settled[u] = d
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush_local(heap, (nd, v))
        for t, qids in targets.items():
            ans = settled.get(t, -1)
            for qi in qids:
                answers[qi] = ans

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, 'w') as fh:
        fh.write('\n'.join(map(str, answers)) + '\n')


if __name__ == '__main__':
    solve()
