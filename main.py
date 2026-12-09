"""Fast exact shortest-path solver for batches of grid mazes.

Reads one batch from /input/<id>.in (the only file in /input) and writes
one answer per maze to /output/<id>.out. Falls back to stdin/stdout when
no /input file exists (local testing).

Each maze: 'S' start, 'E' exit, '.' open, '#' wall. Answer is the fewest
4-directional steps from S to E, or -1 if E is unreachable.

Speed: breadth-first search, layer by layer, over a flat grid padded with
walls, so neighbour checks never need bounds tests. Tokens are split once
in C; per-cell work is a few bytearray lookups.
"""

import os
import sys

WALL = 35  # ord('#')

# Translate table: wall cells ('#') -> 1, every other byte -> 0. Lets one
# bytearray serve as both the wall map and the visited set, so each
# neighbour test is a single lookup instead of two.
_WALL_TABLE = bytes(1 if b == WALL else 0 for b in range(256))


def solve_one(tokens, i):
    """Solve one maze. tokens[i] is R, tokens[i+1] is C, then R row tokens.

    Returns (answer, next_index).
    """
    r = int(tokens[i])
    c = int(tokens[i + 1])
    i += 2
    w = c + 2
    grid = bytearray(b'#' * ((r + 2) * w))
    s = -1
    e = -1
    for rr in range(r):
        row = tokens[i]
        i += 1
        base = (rr + 1) * w + 1
        grid[base:base + c] = row
        j = row.find(b'S')
        if j >= 0:
            s = base + j
        j = row.find(b'E')
        if j >= 0:
            e = base + j
    # Walls are pre-marked visited, so the search only ever tests `seen`.
    seen = bytearray(grid.translate(_WALL_TABLE))
    seen[s] = 1
    # Layer-by-layer frontier lists: iterating a list directly is faster
    # than indexing a single queue, and neighbours are checked inline
    # (no per-cell tuple allocation).
    frontier = [s]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for p in frontier:
            m = p - 1
            if not seen[m]:
                if m == e:
                    return dist, i
                seen[m] = 1
                append(m)
            m = p + 1
            if not seen[m]:
                if m == e:
                    return dist, i
                seen[m] = 1
                append(m)
            m = p - w
            if not seen[m]:
                if m == e:
                    return dist, i
                seen[m] = 1
                append(m)
            m = p + w
            if not seen[m]:
                if m == e:
                    return dist, i
                seen[m] = 1
                append(m)
        frontier = nxt
    return -1, i


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    in_path = None
    case_id = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    for name in names:
        if name.endswith('.in'):
            in_path = os.path.join(in_dir, name)
            case_id = name[:-3]
            break
    if in_path is not None:
        with open(in_path, 'rb') as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    tokens = data.split()
    t = int(tokens[0])
    i = 1
    out = []
    for _ in range(t):
        ans, i = solve_one(tokens, i)
        out.append(str(ans))
    text = '\n'.join(out) + '\n'
    if in_path is not None:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, case_id + '.out'), 'w') as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == '__main__':
    main()
