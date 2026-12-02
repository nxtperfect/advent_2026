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


# assert p1() == 186276
p1()
