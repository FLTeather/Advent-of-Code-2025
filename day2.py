import textwrap
def part1(data):
    total = 0
    for pairs in data.split(","):
        pairs = pairs.split("-")
        for ids in range(int(pairs[0]), int(pairs[1]) + 1):
            ids = str(ids)
            firstpart, secondpart = ids[:len(ids)//2], ids[len(ids)//2:]
            if firstpart == secondpart:
                total += int(ids)

    return total

def part2(data):
    total = 0
    for pairs in data.split(","):
        pairs = pairs.split("-")
        for ids in range(int(pairs[0]), int(pairs[1]) + 1):
            ids = str(ids)
            for x in printDivisors(len(ids)):
                cominations = list(map(''.join, zip(*[iter(ids)]*x)))
                if len(set(cominations)) == 1:
                    total += int(ids)
                    break



    return total


def printDivisors(n):
    # Create a list to store divisors
    divisors = []

    # Iterate from 1 to n and check divisibility
    for i in range(1, n):
        if n % i == 0:
            # If 'i' divides 'n' evenly, it's a divisor
            divisors.append(i)

    return divisors
testData = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"
print(part1(testData))
print(part2(testData))
import BaseCode
BaseCode.run_day(part1, part2, 2)
