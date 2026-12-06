STRING_MAPS = {'1': 'abc', '2': 'def', '3': 'ghi', '4': 'jkl', '5': 'mno',
               '6': 'pqrs', '7': 'tuv', '8': 'wxy', '9': 'z'}


def letter_combinations(digits):
    first_letters = STRING_MAPS[digits[0]]
    second_letters = STRING_MAPS[digits[1]]
    return [first + second for first in first_letters for second in second_letters]


digits = input()
print(letter_combinations(digits))
