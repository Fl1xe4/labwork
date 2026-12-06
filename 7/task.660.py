import sys

def is_perfect(number):
    total = 0
    for divisor in range(1, number):
        if number % divisor == 0:
            total += divisor
    return total == number

numbers = map(int, sys.stdin.read().split())
for number in numbers:
    print(is_perfect(number))
