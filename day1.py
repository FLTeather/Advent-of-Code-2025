def part1(data):
    data = data.split("\n")
    dial = 50
    numOfZeros = 0
    for command in data:
        if command == '':
            continue

        letter, number = command[0], int(command[1:])

        if letter == 'R':
            dial += number

        elif letter == 'L':
            dial -= number
        if dial % 100 == 0:
            numOfZeros += 1
    return numOfZeros

def part2(data):
    data = data.split("\n")
    dial = 50
    numOfZeros = 0
    for command in data:
        if command == '':
            continue

        letter, number = command[0], int(command[1:])
        oldDial = dial

        if letter == 'R':
            dial += number

        elif letter == 'L':
            dial -= number


        numbers = [x for x in range(dial, oldDial, -1) if x % 100 == 0]
        if numbers == []:
            numbers = [x for x in range(dial, oldDial)if x % 100 == 0]


        numOfZeros += len(numbers)

    return numOfZeros


tempData = ["L68",
"L30",
"R48",
"L5",
"R60",
"L55",
"L1",
"L99",
"R14",
"L82"]
#print(part2(tempData))
import BaseCode
BaseCode.run_day(part1, part2, 1)