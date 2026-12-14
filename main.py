"""MST Blitz: total weight of a minimum spanning tree, or -1 if disconnected.

Kruskal on packed integer keys (weight << 17 | edge index) so the sort is a
plain int sort with no key function, then an inlined union-find with path
halving and union by size, stopping as soon as n - 1 tree edges are taken.
"""
import os


def solve(data):
    t = data.split()
    n = int(t[0])
    m = int(t[1])
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    U = list(map(int, t[2::3]))
    V = list(map(int, t[3::3]))
    # index < 2^17 (m <= 100000 < 131072); weights stay exact as Python ints
    keys = [(w << 17) | i for i, w in enumerate(map(int, t[4::3]))]
    keys.sort()
    parent = list(range(n))
    size = [1] * n
    need = n - 1
    total = 0
    mask = (1 << 17) - 1
    for k in keys:
        i = k & mask
        a = U[i]
        b = V[i]
        # find with path halving
        while parent[a] != a:
            pa = parent[parent[a]]
            parent[a] = pa
            a = pa
        while parent[b] != b:
            pb = parent[parent[b]]
            parent[b] = pb
            b = pb
        if a == b:
            continue
        if size[a] < size[b]:
            a, b = b, a
        parent[b] = a
        size[a] += size[b]
        total += k >> 17
        need -= 1
        if not need:
            return total
    return -1


def main():
    ind = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    for name in os.listdir(ind):
        if name.endswith(".in"):
            with open(os.path.join(ind, name), "rb") as f:
                ans = solve(f.read())
            with open(os.path.join(outd, name[:-3] + ".out"), "w") as f:
                f.write("%d\n" % ans)


if __name__ == "__main__":
    main()
