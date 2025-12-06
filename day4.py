
def part1(data):
    count = 0
    rolls = []
    data = data.split("\n")
    for x in range(len(data)):
        for y in range(len(data[x])):
            if data[x][y] == "@":
                rolls.append((x,y))
    possibleMoves = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    for roll in rolls:
        score = 0
        for move in possibleMoves:
            width = len(data[0])


            if roll[0]+move[0] >= width or roll[1]+move[1] >= width:
                continue
            if roll[0]+move[0] < 0 or roll[1]+move[1] < 0:
                continue
            checkPlace = data[roll[0] + move[0]][roll[1] + move[1]]
            if checkPlace == "@":
                score += 1

            if score >= 4:
                break
        if score < 4:
            count += 1

    return count

def part2(data):
    count = 0
    rolls = []
    data = data.split("\n")
    for x in range(len(data)):
        for y in range(len(data[x])):
            if data[x][y] == "@":
                rolls.append((x, y))
    possibleMoves = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    oldCount = -1
    width = len(data[0])
    while oldCount != count:
        oldCount = count
        for roll in rolls:
            score = 0
            for move in possibleMoves:


                if roll[0] + move[0] >= width or roll[1] + move[1] >= width:
                    continue
                if roll[0] + move[0] < 0 or roll[1] + move[1] < 0:
                    continue
                checkPlace = (roll[0] + move[0], roll[1] + move[1])
                if checkPlace in rolls:
                    score += 1
                if score >= 4:
                    break

            if score < 4:
                count += 1
                rolls.remove(roll)

    return count
import BaseCode
BaseCode.run_day(part1, part2, 4)
