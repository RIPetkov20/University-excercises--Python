"""
def FindDayWinner(winner):
    winner = winner.split(" ")
    count1 = 0
    count2 = 0

    for x in winner:
        if x == "Team1":
            count1 = count1 +1
        else:
            count2 = count2 + 1

    if count1 > count2:
        return "Team1"
    elif count2 > count1:
        return "Team2"
    else:
        return "Tie"

print(FindDayWinner("Team1 Team2"))
"""

"""
def checkPerfectNum(num):
    sumOfDivisor = 0

    if num > 0:
        for i in range(1, num):
            if num % i == 0:
                sumOfDivisor = sumOfDivisor + i

        if sumOfDivisor == num:
            return True
        else:
            return False
    else:
        return "Number is not positive so it can't be perfect number."


numbers = []
numbers = input("Enter list of numbers: ").split(" ")

for x in numbers:
    print(checkPerfectNum(int(x)))
"""

"""
def binaryToDecimal(num):
    newNum = 0
    power = 0
    while num > 0:
        newNum = newNum + (num % 10) * (2 ** power)
        power = power + 1
        num = num // 10
    return newNum

print(binaryToDecimal(110110))
"""

"""
def decimalToBinary(num):
    if num == 0:
        return 0

    binary = ""

    while num > 0:
        binary =  str(num % 2) + binary
        num = num // 2

    return binary

print(decimalToBinary(10))
"""

"""
def sumOfMultiplications(list1, list2):
    sum = 0

    len1 = len(list1)
    len2 = len(list2)

    maxLen = max(len1, len2)
    for i in range(maxLen):
        n1 = list1[i % len1]
        n2 = list2[i % len2]

        sum = sum + n1 * n2

    return sum

print(sumOfMultiplications([2, 7], [1, 3, 5, 9]))
"""

"""
def midMaxMin (*numbers):
    if len(numbers) == 0:
        return ["No numbers"]

    sumOfNumbers = 0

    for x in numbers:
        sumOfNumbers = sumOfNumbers + x

    return [float(sumOfNumbers / len(numbers)), max(numbers), min(numbers)]

print(midMaxMin(4, 7, 1, 9, 3))
"""