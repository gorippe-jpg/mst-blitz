"""Self-check: public examples (if a kit path is given) + random graphs vs. a naive Prim."""
import os, random, sys, heapq

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from main import solve


def prim(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((w, v))
        adj[v].append((w, u))
    seen = [False] * n
    h = [(0, 0)]
    tot = cnt = 0
    while h:
        w, x = heapq.heappop(h)
        if seen[x]:
            continue
        seen[x] = True
        tot += w
        cnt += 1
        for e in adj[x]:
            if not seen[e[1]]:
                heapq.heappush(h, e)
    return tot if cnt == n else -1


rng = random.Random(1)
for _ in range(3000):
    n = rng.randint(1, 12)
    m = rng.randint(0, 30)
    hi = rng.choice([3, 10**6, 2**62 - 1])
    edges = [(rng.randrange(n), rng.randrange(n), rng.randint(0, hi)) for _ in range(m)]
    text = "%d %d\n" % (n, m) + "".join("%d %d %d\n" % e for e in edges)
    assert solve(text.encode()) == prim(n, edges), text

if len(sys.argv) > 1:
    ex = sys.argv[1]
    for f in sorted(os.listdir(os.path.join(ex, "input"))):
        got = solve(open(os.path.join(ex, "input", f), "rb").read())
        want = open(os.path.join(ex, "reference", f[:-3] + ".out")).read().strip()
        assert str(got) == want, (f, got, want)
print("ok")
