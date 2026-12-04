test_cases = [
    (3, "rgbrgbrgbr"),
    (2, "?rv"),
    (5, "o??v???y"),
    (4, "??bg?v??"),
    (1, "??b?????"),
    (1, "???"),
]


def min_instr(b):
    for n in range(1, len(b) + 1):
        p = {}
        for i, c in enumerate(b):
            i = i % n
            if c == "?":
                pass
            elif i not in p:
                p[i] = c
            elif p[i] == c:
                pass
            else:
                break
        else:
            return n
    raise RuntimeError(f"did not find program for: {b}")


for n, b in test_cases:
    assert min_instr(b) == n

assert sum(min_instr(b) for _, b in test_cases) == 16

bs = [l.strip() for l in open("inputs/4") if l.strip()]
print(sum(min_instr(l) for l in bs))
print(min_instr("".join(bs)))
