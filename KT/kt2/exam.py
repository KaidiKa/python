"""KT2."""


def switch_lasts_and_firsts(s: str) -> str:
    """
    Move last two characters to the beginning of string and first two characters to the end of string.

    When string length is smaller than 4, return reversed string.

    switch_lasts_and_firsts("ambulance") => "cebulanam"
    switch_lasts_and_firsts("firetruck") => "ckretrufi"
    switch_lasts_and_firsts("car") => "rac"

    :param s:
    :return: modified string
    """
    if len(s) <= 3:
        return s[::-1]
    middle = s[2:len(s) - 2]
    result = s[-2:] + middle + s[0:2]
    return result


def min_diff(nums: list) -> int:
    """
    Find the smallest diff between two integer numbers in the list.

    The list will have at least 2 elements.

    min_diff([1, 2, 3]) => 1
    min_diff([1, 9, 17]) => 8
    min_diff([100, 90]) => 10
    min_diff([1, 100, 1000, 1]) => 0

    :param nums: list of ints, at least 2 elements.
    :return: min diff between 2 numbers.
    """
    if len(nums) == 2:
        result = abs(nums[0] - nums[1])

    else:
        diff_results = []
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                diff = abs(nums[i] - nums[j])
                diff_results.append(diff)
        result = min(diff_results)
    return result


def get_symbols_by_occurrences(text: str) -> dict:
    """
    Return dict where key is the occurrence count and value is a list of corresponding symbols.

    The order of the counts and the symbols is not important.

    get_symbols_by_occurrences("hello") => {1: ['e', 'o', 'h'], 2: ['l']}
    get_symbols_by_occurrences("abcaba") => {2: ['b'], 1: ['c'], 3: ['a']}
    """
    symbol_count = {}
    for char in text:
        if char in symbol_count:
            symbol_count[char] += 1
        else:
            symbol_count[char] = 1

    result_dict = {}
    for char, count in symbol_count.items():
        if count in result_dict:
            result_dict[count].append(char)
        else:
            result_dict[count] = [char]

    return result_dict


def sum_of_digits_recursion(s: str) -> int:
    """
    Return sum of all the digits.

    The input string contains different symbols.
    Sum all the digits.

    The function has to be recursive (no loops allowed).

    sum_of_digits_recursion("123") => 6
    sum_of_digits_recursion("a") => 0
    sum_of_digits_recursion("") => 0
    sum_of_digits_recursion("1-2-3-99") => 24
    """
    if not s:
        return 0
    if s[0].isdigit():
        return int(s[0]) + sum_of_digits_recursion(s[1:])
    else:
        return sum_of_digits_recursion(s[1:])


if __name__ == '__main__':
    print(switch_lasts_and_firsts("ambulance"))  # => "cebulanam"
    print(switch_lasts_and_firsts("firetruck"))  # => "ckretrufi"
    print(switch_lasts_and_firsts("car"))  # => "rac"

    print(min_diff([1, 2, 3]))  # => 1
    print(min_diff([-1, -2, -17]))  # => 8
    print(min_diff([100, 90]))  # => 10
    print(min_diff([1, 100, 1000, 1]))  # => 0

    print(get_symbols_by_occurrences("hello"))  # => {1: ['e', 'o', 'h'], 2: ['l']}
    print(get_symbols_by_occurrences("abcaba"))  # => {2: ['b'], 1: ['c'], 3: ['a']}

    print(sum_of_digits_recursion("123"))  # 6
    print(sum_of_digits_recursion(""))  # 0
    print(sum_of_digits_recursion("a"))  # = > 0
    print(sum_of_digits_recursion("1-2-3-99"))  # = > 24
