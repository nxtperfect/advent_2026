def p1():
    res = 1
    table = {}
    with open("input.txt") as f:
        for line in f:
            num = int(line.strip())
            temp = table.get(num, 0)
            table[num] = temp + 1

    sortedTable = sorted(table, key=table.get, reverse=True)[:3]
    for x in sortedTable:
        res *= x
    print(res)
    return res


def p2():
    # get nearest distance in the prefix dir to zero
    # then get the modulo of that distance
    # by the amount we move
    # and add that to res
    num = 50
    res = 0
    dials = [
        int(line.strip().replace("L", "-").replace("R", ""))
        for line in open("input.txt")
    ]
    for turn in dials:
        if turn < 0:
            div, mod = divmod(turn, -100)
            res += div
            if num != 0 and num + mod <= 0:
                res += 1
        else:
            div, mod = divmod(turn, 100)
            res += div
            if num + mod >= 100:
                res += 1
        num = (num + turn) % 100
    print(f"{res}")


# assert p1() == 186276
p1()
