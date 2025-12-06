
def part1(data):
    data = data.split('\n\n')
    ranges = data[0].split('\n')
    ingredients = data[1].split('\n')

    ranges = [x.split("-") for x in ranges]
    count = 0
    for ingredient in ingredients:
        ingredient = int(ingredient)
        for range in ranges:

            if ingredient >= int(range[0]):
                if ingredient <= int(range[1]):
                    count +=1
                    break

    return count
def part2(data):
    data = data.split('\n\n')
    ranges = data[0].split('\n')
    ranges = [[int(x.split("-")[0]), int(x.split("-")[1])] for x in ranges]
    ranges.sort(key=lambda x: x[0])
    count = -1
    currentLow = 0
    currentHigh = 0
    for pairs in ranges:
        if pairs[0] > currentHigh:
            count += (currentHigh - currentLow)+1
            currentLow = pairs[0]
            currentHigh = pairs[1]
        elif pairs[1] > currentHigh:
            currentHigh = pairs[1]
    count += (currentHigh - currentLow) + 1
    return count


tempData = """3-5
10-14
16-20
12-18

1
5
8
11
17
32"""

import BaseCode
BaseCode.run_day(part1, part2, 5)
