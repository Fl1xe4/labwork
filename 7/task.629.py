def sum_list(numbers):
    total = 0

    for number in numbers:
        total += number

    return total

numbers = list(map(int, input().split()))
print(sum_list(numbers))
