# mst-blitz

Entry for make.fun "Minimum Spanning Tree Blitz". `main.py` reads each `/input/<id>.in` and writes `/output/<id>.out`: the MST weight or -1.

Kruskal over packed int keys (`weight << 17 | index`, a plain int sort), inlined union-find with path halving and union by size, early exit after n-1 tree edges.

Self-check: `python -P -s tests/check.py [kit/examples]` (random graphs vs. naive Prim).
