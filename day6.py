from re import *
from math import prod

def part1(data):
    data = data.split('\n')

    lines = []
    for line in data:
        lines.append(findall(r"\W*(\w+)", line))

    lines.pop(-1)
    key = findall(r'([*+])', data[-1])

    total = 0
    for x in range(len(key)):

        if key[x] == '*':
            total += prod([int(line[x]) for line in lines])
        elif key[x] == '+':
            total += sum([int(line[x]) for line in lines])



    return total



def part2(data):
    data = data.split('\n')
    keys = findall(r'([*+])', data[-1])
    data.pop(-1)
    problems = []
    problem = []
    for y in range(len(data[0])):
        row = []
        for x in range(len(data)):
            if data[x][y] != ' ':
                row.append(data[x][y])
        num = "".join(row)
        if num == "":
            problems.append(problem)
            problem = []
        else:
            problem.append(num)
    problems.append(problem)
    total = 0
    for x in range(len(keys)):

        if keys[x] == '*':
            total += prod([int(line) for line in problems[x]])
        elif keys[x] == '+':
            total += sum([int(line) for line in problems[x]])

    return total


tempData = """123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +"""

import BaseCode
BaseCode.run_day(part1, part2, 6)
