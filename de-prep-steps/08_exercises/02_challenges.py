import os
import sys

sys.path.append(os.getcwd())

from test_api.checks import run_test, skip_test, format_err_msg

# DO NOT CHANGE CODE ABOVE THIS LINE

def is_valid_mobile_number(mobile_number):
    if not isinstance(mobile_number, str):
        return False

    valid_prefixes = ("07", "+447", "00447")

    for prefix in valid_prefixes:
        if mobile_number.startswith(prefix):
            remaining_digits = mobile_number[len(prefix):]
            return len(remaining_digits) == 9 and remaining_digits.isdigit()

    return False
    pass


@run_test
def test_empty_string_invalid():
    assert is_valid_mobile_number("") is False, format_err_msg(
        False, is_valid_mobile_number("")
    )


@run_test
def test_length_less_than_eleven_is_invalid():
    assert is_valid_mobile_number("0754321") is False, format_err_msg(
        False, is_valid_mobile_number("0754321")
    )


@run_test
def test_length_more_than_fourteen_invalid():
    assert is_valid_mobile_number("004471234567890") is False, format_err_msg(
        False, is_valid_mobile_number("004471234567890")
    )


@run_test
def test_valid_examples_length_eleven():
    assert is_valid_mobile_number("07123456789") is True, format_err_msg(
        True, is_valid_mobile_number("07123456789")
    )
    assert is_valid_mobile_number("07284619462") is True, format_err_msg(
        True, is_valid_mobile_number("07284619462")
    )


@run_test
def test_invalid_examples_length_eleven():
    assert is_valid_mobile_number("+4471234567") is False, format_err_msg(
        False, is_valid_mobile_number("+4471234567")
    )
    assert is_valid_mobile_number("00447876543") is False, format_err_msg(
        False, is_valid_mobile_number("00447876543")
    )


@run_test
def test_length_twelve_invalid():
    assert is_valid_mobile_number("071234567890") is False, format_err_msg(
        False, is_valid_mobile_number("071234567890")
    )


@run_test
def test_valid_examples_length_thirteen():
    assert is_valid_mobile_number("+447123456789") is True, format_err_msg(
        True, is_valid_mobile_number("+447123456789")
    )
    assert is_valid_mobile_number("+447395612859") is True, format_err_msg(
        True, is_valid_mobile_number("+447395612859")
    )


@run_test
def test_invalid_examples_length_thirteen():
    assert is_valid_mobile_number("0044712345678") is False, format_err_msg(
        False, is_valid_mobile_number("0044712345678")
    )
    assert is_valid_mobile_number("0739561285901") is False, format_err_msg(
        False, is_valid_mobile_number("0739561285901")
    )


@run_test
def test_valid_examples_length_fourteen():
    assert is_valid_mobile_number("00447123456789") is True, format_err_msg(
        True, is_valid_mobile_number("00447123456789")
    )
    assert is_valid_mobile_number("00447654297190") is True, format_err_msg(
        True, is_valid_mobile_number("00447654297190")
    )


@run_test
def test_invalid_examples_length_fourteen():
    assert is_valid_mobile_number("+4471234567890") is False, format_err_msg(
        False, is_valid_mobile_number("+4471234567890")
    )
    assert is_valid_mobile_number("07102938475610") is False, format_err_msg(
        False, is_valid_mobile_number("07102938475610")
    )


@run_test
def test_invalid_if_contains_non_numeric_characters_other_than_first():
    assert is_valid_mobile_number("0728461a462") is False, format_err_msg(
        False, is_valid_mobile_number("0728461a462")
    )
    assert is_valid_mobile_number("+4473956+2859") is False, format_err_msg(
        False, is_valid_mobile_number("+4473956+2859")
    )
    assert is_valid_mobile_number("00447123!56789") is False, format_err_msg(
        False, is_valid_mobile_number("00447123!56789")
    )


def sum_digits_from_string(string):
    return sum(int(character) for character in string if character.isdigit())
    pass


@run_test
def sum_digits_from_string_should_return_0_for_empty_string():
    result = sum_digits_from_string("")
    expected = 0
    assert result == expected, format_err_msg(expected, result)


@run_test
def sum_digits_from_string_should_return_0_for_non_numeric_string():
    result = sum_digits_from_string("a")
    expected = 0
    assert result == expected, format_err_msg(expected, result)


@run_test
def sum_digits_from_string_should_return_integer_for_single_digit():
    result = sum_digits_from_string("5")
    expected = 5
    assert result == expected, format_err_msg(expected, result)


@run_test
def sum_digits_from_string_should_return_sum_for_two_digits():
    result = sum_digits_from_string("16")
    expected = 7
    assert result == expected, format_err_msg(expected, result)


@run_test
def sum_digits_from_string_should_return_sum_for_three_digits():
    result = sum_digits_from_string("255")
    expected = 12
    assert result == expected, format_err_msg(expected, result)


@run_test
def sum_digits_from_string_should_return_sum_for_mixed_string():
    result = sum_digits_from_string("he12ll3")
    expected = 6
    assert result == expected, format_err_msg(expected, result)


@run_test
def sum_digits_from_string_should_return_0_for_no_numbers():
    result = sum_digits_from_string("northcoders")
    expected = 0
    assert result == expected, format_err_msg(expected, result)


def get_williams(names):
    return [name for name in names if name.split()[-1] == "Williams"]
    pass


@run_test
def get_williams_should_return_empty_list_for_empty_list():
    result = get_williams([])
    expected = []
    assert result == expected, format_err_msg(expected, result)


@run_test
def get_williams_should_return_empty_list_for_single_invalid_item():
    result = get_williams(["Kirsty February"])
    expected = []
    assert result == expected, format_err_msg(expected, result)


@run_test
def get_williams_should_return_single_valid_item():
    result = get_williams(["David Williams"])
    expected = ["David Williams"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def get_williams_should_return_several_valid_items():
    result = get_williams(["David Williams", "Sarah Williams"])
    expected = ["David Williams", "Sarah Williams"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def get_williams_should_return_mixed_items():
    result = get_williams(["Kirsty February", "Sam Williams"])
    expected = ["Sam Williams"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def get_williams_should_return_empty_list_for_mixed_items_with_rogue_williams():
    result = get_williams(["William David", "Cole Williamson"])
    expected = []
    assert result == expected, format_err_msg(expected, result)

def get_factorials(numbers):
    factorials = []

    for number in numbers:
        result = 1
        for value in range(1, number + 1):
            result *= value
        factorials.append(result)

    return factorials
    pass


@run_test
def get_factorials_should_return_empty_list_for_empty_list():
    result = get_factorials([])
    expected = []
    assert result == expected, format_err_msg(expected, result)


@run_test
def get_factorials_should_return_single_item():
    result = get_factorials([3])
    expected = [6]
    assert result == expected, format_err_msg(expected, result)


@run_test
def get_factorials_should_return_multiple_items():
    result = get_factorials([1, 5, 2])
    expected = [1, 120, 2]
    assert result == expected, format_err_msg(expected, result)


@run_test
def get_factorials_should_return_factorial_of_1():
    result = get_factorials([1])
    expected = [1]
    assert result == expected, format_err_msg(expected, result)


def largest_number(number):
    return int("".join(sorted(str(number), reverse=True)))
    pass


@run_test
def largest_number_should_return_single_digit():
    result = largest_number(3)
    expected = 3
    assert result == expected, format_err_msg(expected, result)


@run_test
def largest_number_should_return_double_digits_in_correct_order():
    result = largest_number(43)
    expected = 43
    assert result == expected, format_err_msg(expected, result)


@run_test
def largest_number_should_return_double_digits_in_incorrect_order():
    result = largest_number(34)
    expected = 43
    assert result == expected, format_err_msg(expected, result)


@run_test
def largest_number_should_return_double_digits_repeated():
    result = largest_number(44)
    expected = 44
    assert result == expected, format_err_msg(expected, result)


@run_test
def largest_number_should_return_triple_digits_in_correct_order():
    result = largest_number(321)
    expected = 321
    assert result == expected, format_err_msg(expected, result)


@run_test
def largest_number_should_return_triple_digits_in_incorrect_order():
    result = largest_number(213)
    expected = 321
    assert result == expected, format_err_msg(expected, result)


@run_test
def largest_number_should_return_triple_digits_with_two_repeated():
    result = largest_number(233)
    expected = 332
    assert result == expected, format_err_msg(expected, result)


@run_test
def largest_number_should_return_lots_of_digits():
    result = largest_number(8456329456)
    expected = 9866554432
    assert result == expected, format_err_msg(expected, result)


def generate_matrix(number):
    return [[None for _ in range(number)] for _ in range(number)]
    pass


@run_test
def generate_matrix_should_return_empty_list_for_zero():
    result = generate_matrix(0)
    expected = []
    assert result == expected, format_err_msg(expected, result)


@run_test
def generate_matrix_should_return_single_nested_list_for_single_digit():
    result = generate_matrix(1)
    expected = [[None]]
    assert result == expected, format_err_msg(expected, result)


@run_test
def generate_matrix_should_return_two_nested_lists_for_two_digits():
    result = generate_matrix(2)
    expected = [[None, None], [None, None]]
    assert result == expected, format_err_msg(expected, result)


@run_test
def generate_matrix_should_return_three_nested_lists_for_three_digits():
    result = generate_matrix(3)
    expected = [[None, None, None], [None, None, None], [None, None, None]]
    assert result == expected, format_err_msg(expected, result)


def find_wrong_way_fruit(orchard):
    if len(orchard) < 3:
        return 0

    # The majority fruit is the one facing the right way.
    right_way = max(set(orchard), key=orchard.count)
    return orchard.index(next(fruit for fruit in orchard if fruit != right_way), 0) if orchard.count(right_way) > 1 else 0
    pass


@run_test
def find_wrong_way_fruit_should_return_zero_for_singleton_list():
    result = find_wrong_way_fruit(["apple"])
    expected = 0
    assert result == expected, format_err_msg(expected, result)


@run_test
def find_wrong_way_fruit_should_return_zero_for_list_length_two():
    result = find_wrong_way_fruit(["grape", "eparg"])
    expected = 0
    assert result == expected, format_err_msg(expected, result)


@run_test
def find_wrong_way_fruit_should_find_last_item_if_reversed():
    result = find_wrong_way_fruit(["apple", "apple", "elppa"])
    expected = 2
    assert result == expected, format_err_msg(expected, result)


@run_test
def find_wrong_way_fruit_should_find_first_item_if_reversed():
    result = find_wrong_way_fruit(["elppa", "apple", "apple"])
    expected = 0
    assert result == expected, format_err_msg(expected, result)


@run_test
def find_wrong_way_fruit_should_find_intermediate_reversed_item():
    result = find_wrong_way_fruit(["banana", "ananab", "banana", "banana"])
    expected = 1
    assert result == expected, format_err_msg(expected, result)

def dna_pairs(dna_string):
    pairs = {"G": "C", "C": "G", "T": "A", "A": "T"}
    return [
        base + pairs[base]
        for character in dna_string.upper()
        if (base := character) in pairs
    ]
    pass


@run_test
def dna_pairs_should_return_empty_list_for_empty_string():
    result = dna_pairs("")
    expected = []
    assert result == expected, format_err_msg(expected, result)


@run_test
def dna_pairs_should_return_empty_list_for_single_invalid_letter():
    result = dna_pairs("B")
    expected = []
    assert result == expected, format_err_msg(expected, result)


@run_test
def dna_pairs_should_return_single_valid_uppercase_letter_G():
    result = dna_pairs("G")
    expected = ["GC"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def dna_pairs_should_return_single_valid_uppercase_letter_C():
    result = dna_pairs("C")
    expected = ["CG"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def dna_pairs_should_return_single_valid_uppercase_letter_T():
    result = dna_pairs("T")
    expected = ["TA"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def dna_pairs_should_return_single_valid_uppercase_letter_A():
    result = dna_pairs("A")
    expected = ["AT"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def dna_pairs_should_return_single_valid_lowercase_letter_g():
    result = dna_pairs("g")
    expected = ["GC"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def dna_pairs_should_return_single_valid_lowercase_letter_c():
    result = dna_pairs("c")
    expected = ["CG"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def dna_pairs_should_return_single_valid_lowercase_letter_t():
    result = dna_pairs("t")
    expected = ["TA"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def dna_pairs_should_return_single_valid_lowercase_letter_a():
    result = dna_pairs("a")
    expected = ["AT"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def dna_pairs_should_return_valid_list_for_long_valid_uppercase_string():
    result = dna_pairs("GAT")
    expected = ["GC", "AT", "TA"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def dna_pairs_should_return_valid_list_for_long_uppercase_string_with_invalid_chars():
    result = dna_pairs("GYTC")
    expected = ["GC", "TA", "CG"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def dna_pairs_should_return_valid_list_for_mixed_string():
    result = dna_pairs("CGauTzgAcj")
    expected = ["CG", "GC", "AT", "TA", "GC", "AT", "CG"]
    assert result == expected, format_err_msg(expected, result)

def tally_hashtags_and_mentions(tweet):
    return {
        "hashtags": tweet.count("#"),
        "mentions": tweet.count("@"),
    }
    pass


@run_test
def tally_hashtags_and_mentions_should_return_0_for_empty_tweet():
    result = tally_hashtags_and_mentions("")
    expected = {"hashtags": 0, "mentions": 0}
    assert result == expected, format_err_msg(expected, result)


@run_test
def tally_hashtags_and_mentions_should_return_1_for_single_hashtag():
    result = tally_hashtags_and_mentions("#omg")
    expected = {"hashtags": 1, "mentions": 0}
    assert result == expected, format_err_msg(expected, result)


@run_test
def tally_hashtags_and_mentions_should_return_1_for_single_mention():
    result = tally_hashtags_and_mentions("@paul_c")
    expected = {"hashtags": 0, "mentions": 1}
    assert result == expected, format_err_msg(expected, result)


@run_test
def tally_hashtags_and_mentions_should_return_1_for_tweet_containing_single_hashtag():
    result = tally_hashtags_and_mentions("Best place to learn #python?")
    expected = {"hashtags": 1, "mentions": 0}
    assert result == expected, format_err_msg(expected, result)


@run_test
def tally_hashtags_and_mentions_should_return_1_for_tweet_containing_single_mention():
    result = tally_hashtags_and_mentions("Need coding help, paging @Danika ...")
    expected = {"hashtags": 0, "mentions": 1}
    assert result == expected, format_err_msg(expected, result)


@run_test
def tally_hashtags_and_mentions_should_return_several_hashtags_and_mentions():
    result = tally_hashtags_and_mentions(
        "So excited to start at @northcoders on Monday! #learntocode #codingbootcamp"
    )
    expected = {"hashtags": 2, "mentions": 1}
    assert result == expected, format_err_msg(expected, result)


@run_test
def tally_hashtags_and_mentions_should_return_several_hashtags_and_mentions_mixed():
    result = tally_hashtags_and_mentions(
        "Thanks to @Alex and @Cat for helping with my #python #coding"
    )
    expected = {"hashtags": 2, "mentions": 2}
    assert result == expected, format_err_msg(expected, result)


if __name__ == "__main__":
    test_empty_string_invalid()
    test_length_less_than_eleven_is_invalid()
    test_length_more_than_fourteen_invalid()
    test_valid_examples_length_eleven()
    test_invalid_examples_length_eleven()
    test_length_twelve_invalid()
    test_valid_examples_length_thirteen()
    test_invalid_examples_length_thirteen()
    test_valid_examples_length_fourteen()
    test_invalid_examples_length_fourteen()
    test_invalid_if_contains_non_numeric_characters_other_than_first()

    sum_digits_from_string_should_return_0_for_empty_string()
    sum_digits_from_string_should_return_0_for_non_numeric_string()
    sum_digits_from_string_should_return_integer_for_single_digit()
    sum_digits_from_string_should_return_sum_for_two_digits()
    sum_digits_from_string_should_return_sum_for_three_digits()
    sum_digits_from_string_should_return_sum_for_mixed_string()
    sum_digits_from_string_should_return_0_for_no_numbers()

    get_williams_should_return_empty_list_for_empty_list()
    get_williams_should_return_empty_list_for_single_invalid_item()
    get_williams_should_return_single_valid_item()
    get_williams_should_return_several_valid_items()
    get_williams_should_return_mixed_items()
    get_williams_should_return_empty_list_for_mixed_items_with_rogue_williams()

    get_factorials_should_return_empty_list_for_empty_list()
    get_factorials_should_return_single_item()
    get_factorials_should_return_multiple_items()
    get_factorials_should_return_factorial_of_1()

    largest_number_should_return_single_digit()
    largest_number_should_return_double_digits_in_correct_order()
    largest_number_should_return_double_digits_in_incorrect_order()
    largest_number_should_return_double_digits_repeated()
    largest_number_should_return_triple_digits_in_correct_order()
    largest_number_should_return_triple_digits_in_incorrect_order()
    largest_number_should_return_triple_digits_with_two_repeated()
    largest_number_should_return_lots_of_digits()

    generate_matrix_should_return_empty_list_for_zero()
    generate_matrix_should_return_single_nested_list_for_single_digit()
    generate_matrix_should_return_two_nested_lists_for_two_digits()
    generate_matrix_should_return_three_nested_lists_for_three_digits()

    find_wrong_way_fruit_should_return_zero_for_singleton_list()
    find_wrong_way_fruit_should_return_zero_for_list_length_two()
    find_wrong_way_fruit_should_find_last_item_if_reversed()
    find_wrong_way_fruit_should_find_first_item_if_reversed()
    find_wrong_way_fruit_should_find_intermediate_reversed_item()

    dna_pairs_should_return_empty_list_for_empty_string()
    dna_pairs_should_return_empty_list_for_single_invalid_letter()
    dna_pairs_should_return_single_valid_uppercase_letter_G()
    dna_pairs_should_return_single_valid_uppercase_letter_C()
    dna_pairs_should_return_single_valid_uppercase_letter_T()
    dna_pairs_should_return_single_valid_uppercase_letter_A()
    dna_pairs_should_return_single_valid_lowercase_letter_g()
    dna_pairs_should_return_single_valid_lowercase_letter_c()
    dna_pairs_should_return_single_valid_lowercase_letter_t()
    dna_pairs_should_return_single_valid_lowercase_letter_a()
    dna_pairs_should_return_valid_list_for_long_valid_uppercase_string()
    dna_pairs_should_return_valid_list_for_long_uppercase_string_with_invalid_chars()
    dna_pairs_should_return_valid_list_for_mixed_string()

    tally_hashtags_and_mentions_should_return_0_for_empty_tweet()
    tally_hashtags_and_mentions_should_return_1_for_single_hashtag()
    tally_hashtags_and_mentions_should_return_1_for_single_mention()
    tally_hashtags_and_mentions_should_return_1_for_tweet_containing_single_hashtag()
    tally_hashtags_and_mentions_should_return_1_for_tweet_containing_single_mention()
    tally_hashtags_and_mentions_should_return_several_hashtags_and_mentions()
    tally_hashtags_and_mentions_should_return_several_hashtags_and_mentions_mixed()
