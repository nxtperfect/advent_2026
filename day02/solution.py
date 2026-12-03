def p1():
    waypoints = "roygbv"
    charToInt = {char: index for index, char in enumerate(waypoints)}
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
