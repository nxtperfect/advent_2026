def p1():
        positions = set()
        maxLength = 0
        with open("input.txt") as f:
                for y, line in enumerate(f):
                        line = line.strip()
                        maxLength = len(line)
                        for x, c in enumerate(line):
                                if c != '#':
                                        continue

                        positions.add((y,x))
                res = 0
                for y, x in positions:
                        for i in range(1, maxLength-max(y, x)+1):
                                if ((y, x+i) in positions and
                                (y+i, x) in positions and
                                (y+i, x+i) in positions):
                                        res += 1
        print(res)
        return res

p1()
