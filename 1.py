from collections import defaultdict
from functools import reduce

cc = defaultdict(int)

for line in open("inputs/1"):
    cc[int(line)] += 1

for part, rev in (1, True), (2, False):
    print(
        f"part {part}:",
        reduce(
            (lambda acc, x: acc * x[0]),
            sorted(cc.items(), key=(lambda x: x[1]), reverse=rev)[:3],
            1,
        ),
    )
