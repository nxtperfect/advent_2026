def p1():
    waypoints = "roygbv"
    charToInt = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b':4, 'v':5}
    with open("input.txt") as f:
        for l in f:
            currentPosition = 0
            res = 0
            line = l.strip()
            for c in line:
                pos = charToInt.get(c)
                if pos == currentPosition:
                    res += len(waypoints)
                    currentPosition = pos
                    continue
                if pos < currentPosition:
                    res += len(waypoints) - (currentPosition - pos)
                    currentPosition = pos
                    continue
                if pos > currentPosition:
                    res += pos - currentPosition
                    currentPosition = pos
                    continue
            print(res)
            return res


# assert p1() == 11
p1()
