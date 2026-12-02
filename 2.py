from itertools import cycle


def dist(prog):
    road = cycle("roygbv")
    next(road)
    dist = 0
    for w in prog:
        while True:
            dist += 1
            if next(road) == w:
                break
    return dist


def rearrange(p):
    return "".join(sorted(p, key=lambda c: "rvbgyo".index(c)))


prog = open("inputs/2").read().strip()
print("part 1:", dist(prog))
print("part 2:", dist(rearrange(prog)))
