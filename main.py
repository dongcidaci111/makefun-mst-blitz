"""Exact minimum spanning tree weight, tuned for CPU time.

The input is one graph: a first line ``n m`` then ``m`` lines
``u v w`` with 0-based vertices and weights below 2**62.  The answer
is the exact MST total weight, or -1 when the graph is disconnected.

Speed notes, from local timing against plainer Kruskal variants on
the practice case and on synthetic dense / repeated-weight / chain /
star / disconnected shapes:

* Parsing dominates, so the whole file is turned into a JSON array
  in two C passes (translate the separators to commas, then
  ``json.loads``) instead of ``split`` + ``map(int, ...)``; that was
  roughly a third faster on every shape tried, big weights included.
* Edges are never materialised as tuples.  ``sorted`` orders the
  positions of the weights inside the flat integer list, with the
  list's own ``__getitem__`` as the key, so sorting stays in C and
  the union-find loop reads ``u``/``v``/``w`` by offset.
* Union-find uses union by size (depth stays logarithmic, so no
  path compression writes are needed) and stops as soon as n-1
  edges are taken.  Loops and repeated edges need no special case:
  a loop's ends always share a root.
* Two header-only exits: one vertex answers 0, and fewer than n-1
  edges cannot connect the graph, so both skip parsing the body.
"""

import json
import os

_SEPARATORS = bytes.maketrans(b" \n", b",,")


def solve(data):
    """Return the MST total weight of the graph in ``data``, or -1."""
    head = data[: data.find(b"\n")].split()
    n = int(head[0])
    if n == 1:
        return 0
    if int(head[1]) < n - 1:
        return -1

    a = json.loads(b"[" + data.rstrip().translate(_SEPARATORS) + b"]")
    order = list(range(4, len(a), 3))
    order.sort(key=a.__getitem__)

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        ru = a[i - 2]
        rv = a[i - 1]
        while parent[ru] != ru:
            ru = parent[ru]
        while parent[rv] != rv:
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += a[i]
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        answer = solve(f.read())
    os.makedirs("/output", exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
