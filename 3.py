from collections import defaultdict

test_cases = [
    (
        1,
        """
        #...#
        .....
        .....
        .....
        #...#
        """,
    ),
    (
        1,
        """
        .#..#
        .....
        .....
        .#..#
        .....
        """,
    ),
    (
        1,
        """
        .....
        .....
        .##..
        .##..
        .....
        """,
    ),
    (
        1,
        """
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
        """,
    ),
    (
        2,
        """
        #..#
        .##.
        .##.
        #..#
        """,
    ),
    (
        2,
        """
        #...#
        .....
        ..#.#
        .....
        #.#.#
        """,
    ),
    (
        2,
        """
        #...#..
        .......
        ..#...#
        .......
        #...#..
        .......
        ..#...#
        """,
    ),
    (
        2,
        """
        .##..
        .##.#
        .....
        #.##.
        ..##.
        """,
    ),
    (
        5,
        """
        #.#.#
        .....
        #.#.#
        .....
        #.#.#
        """,
    ),
    (
        30,
        """
        #####
        #####
        #####
        #####
        #####
        """,
    ),
]


def count_squares(ls):
    m = defaultdict(bool)
    for y, cs in enumerate(filter(lambda l: l, (l.strip() for l in ls.splitlines()))):
        for x, c in enumerate(cs):
            m[(y, x)] = c == "#"
    my = y
    mx = x
    n = 0
    for y in range(my):
        for x in range(mx):
            if not m[y, x]:
                continue
            for x2 in range(x + 1, mx + 1):
                if not m[y, x2]:
                    continue
                s = x2 - x
                if not m[y + s, x]:
                    continue
                if not m[y + s, x2]:
                    continue
                n += 1
    return n


for n, c in test_cases:
    assert count_squares(c) == n

print(count_squares(open("inputs/3").read()))
