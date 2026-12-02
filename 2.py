from itertools import cycle

road = cycle("roygbv")
prog = input()

dist = 0

next(road)

for w in prog:
    while True:
        dist += 1
        if next(road) == w:
            break

print(dist)
