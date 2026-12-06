def remove_duplicates(numbers):
    unique_numbers = []
    for number in numbers:
        if number not in unique_numbers:
            unique_numbers.append(number)
    print(*unique_numbers)


numbers = input().split()
remove_duplicates(numbers)
