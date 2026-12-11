import os
import sys

sys.path.append(os.getcwd())

from test_api.checks import run_test, skip_test, format_err_msg

# DO NOT CHANGE CODE ABOVE THIS LINE

def check_word_ends_with_ing(word):
    return word.endswith("ing")
    pass


@run_test
def test_check_word_ends_with_ing():
    assert check_word_ends_with_ing("doing") is True, format_err_msg(
        True, check_word_ends_with_ing("doing")
    )
    assert check_word_ends_with_ing("eating") is True, format_err_msg(
        True, check_word_ends_with_ing("eating")
    )
    assert check_word_ends_with_ing("cry") is False, format_err_msg(
        False, check_word_ends_with_ing("cry")
    )
    assert check_word_ends_with_ing("coder") is False, format_err_msg(
        False, check_word_ends_with_ing("coder")
    )


def get_remainder(a, b):
    return a % b
    pass


@run_test
def test_get_remainder():
    assert get_remainder(10, 2) == 0, format_err_msg(0, get_remainder(10, 2))
    assert get_remainder(119, 10) == 9, format_err_msg(
        9, get_remainder(119, 10)
    )
    assert get_remainder(50, 6) == 2, format_err_msg(2, get_remainder(50, 6))


def access_object(obj, key):
    return obj.get(key, "property not found")
    pass


@run_test
def test_access_object():
    assert (
        access_object({"name": "nara", "age": 5}, "name") == "nara"
    ), format_err_msg(
        "nara", access_object({"name": "nara", "age": 5}, "name")
    )
    assert (
        access_object({"name": "nara", "age": 5}, "age") == 5
    ), format_err_msg(5, access_object({"name": "nara", "age": 5}, "age"))
    assert (
        access_object({"name": "nara", "age": 5}, "email")
        == "property not found"
    ), format_err_msg(
        "property not found",
        access_object({"name": "nara", "age": 5}, "email"),
    )


def get_positive_numbers(num_list):
    return [number for number in num_list if number > 0]
    pass


@run_test
def test_get_positive_numbers():
    assert get_positive_numbers([1, -1, 2, -2, 3, -3]) == [
        1,
        2,
        3,
    ], format_err_msg([1, 2, 3], get_positive_numbers([1, -1, 2, -2, 3, -3]))
    assert get_positive_numbers([-80, 9, 100, 13, 20, -7]) == [
        9,
        100,
        13,
        20,
    ], format_err_msg(
        [9, 100, 13, 20], get_positive_numbers([-80, 9, 100, 13, 20, -7])
    )
    assert get_positive_numbers([-1, -50, -999]) == [], format_err_msg(
        [], get_positive_numbers([-1, -50, -999])
    )


def collect_the_vowels(sample_string):
    vowels = "aeiou"
    return "".join(char for char in sample_string if char.lower() in vowels)
    pass


@run_test
def test_collect_the_vowels():
    assert collect_the_vowels("a") == "a", format_err_msg(
        "a", collect_the_vowels("a")
    )
    assert collect_the_vowels("bcd") == "", format_err_msg(
        "", collect_the_vowels("bcd")
    )
    assert collect_the_vowels("bcdepiaouk") == "eiaou", format_err_msg(
        "eiaou", collect_the_vowels("bcdepiaouk")
    )


def access_item(sample_list, index):
    return sample_list[index % len(sample_list)]
    pass


@run_test
def test_access_item_retrieves_item_when_passed_index_less_than_list_len():
    assert access_item(["a", "b", "c", "d"], 2) == "c", format_err_msg(
        "c", access_item(["a", "b", "c", "d"], 2)
    )
    assert access_item(["a", "b", "c", "d"], 0) == "a", format_err_msg(
        "a", access_item(["a", "b", "c", "d"], 0)
    )
    assert access_item(["a", "b", "c", "d"], 3) == "d", format_err_msg(
        "d", access_item(["a", "b", "c", "d"], 3)
    )


@run_test
def test_access_item_retrieves_item_when_passed_index_greater_or_equal_to_list_len():
    assert access_item(["a", "b", "c", "d"], 4) == "a", format_err_msg(
        "a", access_item(["a", "b", "c", "d"], 4)
    )
    assert access_item(["a", "b", "c", "d"], 6) == "c", format_err_msg(
        "c", access_item(["a", "b", "c", "d"], 6)
    )
    assert access_item(["a", "b", "c", "d"], 10) == "c", format_err_msg(
        "c", access_item(["a", "b", "c", "d"], 10)
    )


if __name__ == "__main__":
    test_check_word_ends_with_ing()
    test_get_remainder()
    test_access_object()
    test_get_positive_numbers()
    test_access_item_retrieves_item_when_passed_index_greater_or_equal_to_list_len()
    test_access_item_retrieves_item_when_passed_index_less_than_list_len()
