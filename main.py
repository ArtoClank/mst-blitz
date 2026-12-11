"""Minimum spanning tree solver for the make.fun MST Blitz bounty.

Reads the graph from /input/<id>.in (the only file in /input) and writes the
exact total weight of a minimum spanning tree, or -1 when the graph is not
connected, to /output/<id>.out. Standard input and output are not used.

Method: Kruskal's algorithm, tuned for speed in pure Python (stdlib only).
Each edge is packed into a single int, key = (w << 34) | (u << 17) | v, so
the sort compares plain ints in C and orders edges by weight first (u and v
only break ties). Union-find is iterative with path halving and union by
size, inlined in the main loop. Exact Python ints throughout: weights run
to 2**62 - 1 and totals past 2**63, so floats are never used.
"""

import os


def main():
    # The sandbox mounts the case at /input and /output; under the local
    # process driver the same mounts are exposed through these variables
    # (they hold /input and /output on the server, host paths locally).
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as f:
        data = f.read()
    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    if n == 1:
        ans = 0
    elif m == 0:
        ans = -1
    else:
        # Pack each edge into one int so the sort compares plain ints in C:
        # key = (w << 34) | (u << 17) | v  (w < 2**62, u/v < 2**17). The sort
        # orders by weight first; u and v only break ties, and the MST total
        # is the same for every tie order, so the packing is exact.
        keys = [(w << 34) | (u << 17) | v for u, v, w in zip(it, it, it)]
        keys.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for k in keys:
            w = k >> 34
            u = (k >> 17) & 131071
            v = k & 131071
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    os.makedirs(out_dir, exist_ok=True)
    with open(out_dir + "/" + name[:-3] + ".out", "w") as f:
        f.write(str(ans) + "\n")


main()
