"""64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.

Reads a batch from /input/<id>.in (the only file in /input) and writes one
answer line per maze to /output/<id>.out. When /input holds no .in file it
falls back to reading stdin and writing stdout (the public sample check).

Method: bidirectional breadth-first search over a flat grid padded with a
wall border, so neighbour lookups need no bounds checks. The side with the
smaller frontier expands one level at a time; the search stops the moment a
frontier touches a cell the other side has already reached. Distances are
plain int lists, queues are plain lists used as stacks of levels, and all
parsing is one C-speed bytes split. Stdlib only, no network, deterministic.
"""

import os
import sys

WALL = 35  # ord('#')


def bfs(grid, start, goal, stride, size):
    """Shortest 4-directional path length, or -1 if unreachable."""
    ds = [-1] * size
    de = [-1] * size
    ds[start] = 0
    de[goal] = 0
    front_s = [start]
    front_e = [goal]
    while front_s and front_e:
        if len(front_s) <= len(front_e):
            depth = ds[front_s[0]] + 1
            nxt = []
            append = nxt.append
            for u in front_s:
                v = u - 1
                if ds[v] < 0 and grid[v] != WALL:
                    other = de[v]
                    if other >= 0:
                        return depth + other
                    ds[v] = depth
                    append(v)
                v = u + 1
                if ds[v] < 0 and grid[v] != WALL:
                    other = de[v]
                    if other >= 0:
                        return depth + other
                    ds[v] = depth
                    append(v)
                v = u - stride
                if ds[v] < 0 and grid[v] != WALL:
                    other = de[v]
                    if other >= 0:
                        return depth + other
                    ds[v] = depth
                    append(v)
                v = u + stride
                if ds[v] < 0 and grid[v] != WALL:
                    other = de[v]
                    if other >= 0:
                        return depth + other
                    ds[v] = depth
                    append(v)
            front_s = nxt
        else:
            depth = de[front_e[0]] + 1
            nxt = []
            append = nxt.append
            for u in front_e:
                v = u - 1
                if de[v] < 0 and grid[v] != WALL:
                    other = ds[v]
                    if other >= 0:
                        return depth + other
                    de[v] = depth
                    append(v)
                v = u + 1
                if de[v] < 0 and grid[v] != WALL:
                    other = ds[v]
                    if other >= 0:
                        return depth + other
                    de[v] = depth
                    append(v)
                v = u - stride
                if de[v] < 0 and grid[v] != WALL:
                    other = ds[v]
                    if other >= 0:
                        return depth + other
                    de[v] = depth
                    append(v)
                v = u + stride
                if de[v] < 0 and grid[v] != WALL:
                    other = ds[v]
                    if other >= 0:
                        return depth + other
                    de[v] = depth
                    append(v)
            front_e = nxt
    return -1


def solve(data):
    """Solve every maze in the batch; return the answer bytes."""
    toks = data.split()
    if not toks:
        return b""
    total = int(toks[0])
    pos = 1
    answers = []
    for _ in range(total):
        rows = int(toks[pos])
        cols = int(toks[pos + 1])
        pos += 2
        stride = cols + 2
        size = (rows + 2) * stride
        grid = bytearray(b"#" * size)
        start = goal = -1
        for r in range(rows):
            line = toks[pos]
            pos += 1
            base = (r + 1) * stride + 1
            grid[base:base + cols] = line
            k = line.find(b"S")
            if k >= 0:
                start = base + k
            k = line.find(b"E")
            if k >= 0:
                goal = base + k
        answers.append(str(bfs(grid, start, goal, stride, size)))
    return ("\n".join(answers) + "\n").encode()


def main():
    in_path = None
    out_path = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_path = "/input/" + name
            out_path = "/output/" + name[:-3] + ".out"
            break
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        result = solve(data)
        try:
            os.makedirs("/output", exist_ok=True)
        except OSError:
            pass
        with open(out_path, "wb") as f:
            f.write(result)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
