"""64-Maze Blitz: shortest paths, computed from both ends at once (bidirectional BFS on a wall-padded grid).

For every maze in the batch this program writes the fewest steps
from S to E, or -1 when E cannot be reached.

Method: bidirectional breadth-first search. Two frontiers grow one
layer at a time — always the smaller one — and the search stops the
moment a cell is reached from both sides, which for most mazes
touches a small fraction of the grid. The grid is first padded with
a one-cell wall frame, so neighbour steps are pure index arithmetic
(+1, -1, +width, -width) with no edge checks in the hot loop, and
distances live in flat lists indexed by cell.

A whole test holds at most 250,000 cells and the cap is 0.75 s of
wall time including Python's start, so the program is kept lean:
no recursion, no objects, one pass over the input.

Input and output follow the brief: in grading, the batch is read
from the one file in /input and answers written to /output with the
same base name; with no /input file, the batch is read from
standard input and the answers printed.
"""

import os
import sys


def shortest(grid_rows, R, C):
    W = C + 2
    wall_row = "#" * W
    parts = [wall_row]
    for row in grid_rows:
        parts.append("#" + row + "#")
    parts.append(wall_row)
    g = "".join(parts)
    s = g.find("S")
    e = g.find("E")
    if s < 0 or e < 0:
        return -1
    n = len(g)
    ds = [-1] * n
    de = [-1] * n
    ds[s] = 0
    de[e] = 0
    fs = [s]
    fe = [e]
    d_s = 0
    d_e = 0
    while fs and fe:
        if len(fs) <= len(fe):
            d_s += 1
            nf = []
            for u in fs:
                for v in (u - 1, u + 1, u - W, u + W):
                    if ds[v] < 0 and g[v] != "#":
                        dv = de[v]
                        if dv >= 0:
                            return d_s + dv
                        ds[v] = d_s
                        nf.append(v)
            fs = nf
        else:
            d_e += 1
            nf = []
            for u in fe:
                for v in (u - 1, u + 1, u - W, u + W):
                    if de[v] < 0 and g[v] != "#":
                        dv = ds[v]
                        if dv >= 0:
                            return d_e + dv
                        de[v] = d_e
                        nf.append(v)
            fe = nf
    return -1


def solve_text(text):
    lines = text.split("\n")
    pos = 0
    while pos < len(lines) and lines[pos] == "":
        pos += 1
    if pos >= len(lines):
        return ""
    t = int(lines[pos])
    pos += 1
    out = []
    for _ in range(t):
        while pos < len(lines) and lines[pos] == "":
            pos += 1
        r, c = (int(x) for x in lines[pos].split())
        pos += 1
        rows = lines[pos:pos + r]
        pos += r
        out.append(str(shortest(rows, r, c)))
    return "\n".join(out) + "\n"


def main():
    in_dir = "/input"
    if os.path.isdir(in_dir):
        names = [x for x in os.listdir(in_dir) if x.endswith(".in")]
        if names:
            name = names[0]
            with open(os.path.join(in_dir, name), encoding="utf-8") as fh:
                text = fh.read()
            result = solve_text(text)
            os.makedirs("/output", exist_ok=True)
            with open(os.path.join("/output", name[:-3] + ".out"), "w", encoding="utf-8") as fh:
                fh.write(result)
            return
    sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
