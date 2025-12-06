
def part1(data):
    data = data.split("\n")
    total = 0
    for bank in data:
        num1 = 0
        num2 = 0
        for digit in bank:

            currentValue = int(str(num1) + str(num2))
            if int(str(num2) + str(digit)) > currentValue:
                num1 = num2
                num2 = int(digit)
            elif int(str(num1) + str(digit)) > currentValue:
                num2 = int(digit)

        total += int(str(num1) + str(num2))
    return total



def part2(data):
    data = data.split("\n")
    total = 0
    for bank in data:
        numbers = bank[:12]
        base_value = int(''.join(numbers))
        for x in range(12, len(bank)):
          pass


        print(numbers)



        total += int(''.join(numbers))



    return total

tempData = "987654321111111\n811111111111119\n234234234234278\n818181911112111"

#print(part1(tempData))
print(part2(tempData))
import BaseCode
#BaseCode.run_day(part1, part2, 3)
