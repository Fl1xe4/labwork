import sys

def is_even(number):
    return number % 2 == 0

numbers = map(int, sys.stdin.read().split())
for number in numbers:
    print(is_even(number))
