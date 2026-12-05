import re
from itertools import product


def decode_op(m):
    if m["n"]:
        n = int(m["n"])
        if m["o"] == "*":
            return lambda x: x * n
        if m["o"] == "/":
            return lambda x: x // n
        n = str(n)
        return lambda x: int(str(x) + n)
    if m["a"]:
        a, b = m["a"], m["b"]
        return lambda x: int(str(x).replace(a, b))
    if m["f"] == "oct":
        return lambda x: int(oct(x)[2:])
    if m["f"] == "bksp":
        return lambda x: x // 10
    if m["u"]:
        raise ValueError(f"cannot decode op: {m['u']}")
    raise ValueError


def decode_ops(p):
    for m in re.finditer(
        r"\[(?:(?P<o>[*/]?)(?P<n>\d+)|(?P<a>\d+)->(?P<b>\d+)|(?P<f>oct|bksp))\]\s*|(?P<u>.+)",
        p,
    ):
        yield decode_op(m)


def reachable_numbers(btns):
    ops = [*decode_ops(btns), None]
    r = set()
    for p in product(ops, ops, ops):
        n = 0
        s = [n]
        for i in p:
            if i is None:
                break
            n = i(n)
            s.append(n)
        r.add(n)
        if n == 131:
            print(s, p)
    return r


def reachable_numbers2(btns):
    ops = list(decode_ops(btns))
    r = set()
    n = {0}

    while n:
        n, xs = set(), n
        for x in xs:
            r.add(x)
            for o in ops:
                y = o(x)
                if y == x or y > 9999:
                    continue
                if y in r:
                    continue
                n.add(y)

    return r


ops = list(decode_ops("[9] [*9] [/2] [1->9] [oct] [bksp]"))

assert ops[0](0) == 9
assert ops[0](1) == 19
assert ops[1](0) == 0
assert ops[1](2) == 18
assert ops[2](2) == 1
assert ops[3](919) == 999
assert ops[4](9) == 11
assert ops[5](99) == 9

for o in ops[1:]:
    assert o(0) == 0


ns = reachable_numbers("[9] [*9] [/2] [1->9] [oct] [bksp]")
assert ns == {
    0,
    1,
    2,
    4,
    5,
    8,
    9,
    11,
    13,
    36,
    40,
    49,
    81,
    89,
    99,
    119,
    121,
    143,
    729,
    819,
    891,
    999,
}
assert sum(ns) == 4268
assert sum(reachable_numbers2("[9] [*9] [/2] [1->9] [oct] [bksp]")) == 35332647

print("part 1:", sum(reachable_numbers(open("inputs/5").read())))
print("part 2:", sum(reachable_numbers2(open("inputs/5").read())))
