import os
import sys

sys.path.append(os.getcwd())

from test_api.checks import run_test, skip_test, format_err_msg

# DO NOT CHANGE CODE ABOVE THIS LINE
def valid_triangles(triangles):
    count = 0

    for a, b, c in triangles:
        if a + b > c and a + c > b and b + c > a:
            count += 1

    return count
    pass


@run_test
def test_valid_triangles_returns_0_when_passed_no_triangles():
    assert valid_triangles([]) == 0, format_err_msg(0, valid_triangles([]))


@run_test
def test_valid_triangles_returns_0_when_passed_a_list_with_no_valid_triangles():
    assert valid_triangles([[5, 10, 25]]) == 0, format_err_msg(
        0, valid_triangles([[5, 10, 25]])
    )


@run_test
def test_valid_triangles_returns_1_when_passed_a_list_with_a_single_valid_triangle():
    assert valid_triangles([[5, 4, 5]]) == 1, format_err_msg(
        1, valid_triangles([[5, 4, 5]])
    )


@run_test
def test_valid_triangles_returns_2_when_passed_a_list_with_2_valid_and_1_invalid_triangle():
    assert (
        valid_triangles([[5, 10, 25], [5, 4, 5], [542, 586, 419]]) == 2
    ), format_err_msg(
        2, valid_triangles([[5, 10, 25], [5, 4, 5], [542, 586, 419]])
    )


def counter_spy(people):
    return sorted(
        name for name in people
        if not any(letter in name.lower() for letter in "spy")
    )
    pass


@run_test
def test_counter_spy_returns_an_empty_list_if_the_only_person_is_a_spy():
    assert counter_spy(["Simon"]) == [], format_err_msg(
        [], counter_spy(["Simon"])
    )


@run_test
def test_counter_spy_returns_a_list_with_all_spies_removed():
    assert counter_spy(["Simon", "Cat", "Kyle"]) == ["Cat"], format_err_msg(
        ["Cat"], counter_spy(["Simon", "Cat", "Kyle"])
    )
    assert counter_spy(["Simon", "Alex", "Kyle", "Cat", "Chon", "Danika"]) == [
        "Alex",
        "Cat",
        "Chon",
        "Danika",
    ], format_err_msg(
        ["Alex", "Cat", "Chon", "Danika"],
        counter_spy(["Simon", "Alex", "Kyle", "Cat", "Chon", "Danika"]),
    )


@run_test
def test_counter_spy_returns_a_list_with_names_in_alphabetical_order():
    assert counter_spy(["Simon", "Cat", "Kyle", "Danika", "Alex", "Chon"]) == [
        "Alex",
        "Cat",
        "Chon",
        "Danika",
    ], format_err_msg(
        ["Alex", "Cat", "Chon", "Danika"],
        counter_spy(["Simon", "Cat", "Kyle", "Danika", "Alex", "Chon"]),
    )


def convert_time_string(sample_string):
    hours, minutes = map(int, sample_string.split(":"))

    if 1 <= hours <= 12:
        return sample_string

    return f"{hours % 12 or 12:02d}:{minutes:02d}"
    pass


@run_test
def test_convert_time_string_returns_the_string_unchanged_if_already_within_the_right_format():
    assert convert_time_string("06:28") == "06:28", format_err_msg(
        "06:28", convert_time_string("06:28")
    )


@run_test
def test_convert_time_string_converts_an_afternoon_time_to_the_12_hour_format():
    assert convert_time_string("16:07") == "04:07", format_err_msg(
        "04:07", convert_time_string("16:07")
    )


@run_test
def test_convert_time_string_converts_times_in_the_hour_after_midnight_to_the_12_hour_format():
    assert convert_time_string("00:56") == "12:56", format_err_msg(
        "12:56", convert_time_string("00:56")
    )
    assert convert_time_string("00:00") == "12:00", format_err_msg(
        "12:00", convert_time_string("00:00")
    )


def get_palindromes(word_list):
    return [word for word in word_list if word == word[::-1]]
    pass


@run_test
def test_get_palindromes_returns_empty_list_when_passed_empty_list():
    assert get_palindromes([]) == [], format_err_msg([], get_palindromes([]))


@run_test
def test_get_palindromes_identifies_palindromes():
    assert get_palindromes(["racecar"]) == ["racecar"], format_err_msg(
        ["racecar"], get_palindromes(["racecar"])
    )
    assert get_palindromes(["racecar", "racecar"]) == [
        "racecar",
        "racecar",
    ], format_err_msg(
        ["racecar", "racecar"], get_palindromes(["racecar", "racecar"])
    )


@run_test
def test_get_palindromes_ignores_non_palindromes():
    assert get_palindromes(["racecar", "kayak", "tacocat"]) == [
        "racecar",
        "kayak",
        "tacocat",
    ], format_err_msg(
        ["racecar", "kayak", "tacocat"],
        get_palindromes(["racecar", "kayak", "tacocat"]),
    )
    assert get_palindromes(["pineapple", "pony", "racecar"]) == [
        "racecar"
    ], format_err_msg(
        ["pineapple", "pony", "racecar"], get_palindromes(["racecar"])
    )


@run_test
def test_get_palindromes_returns_empty_list_when_passed_no_palindromes():
    assert (
        get_palindromes(["pineapple", "watermelon", "pony"]) == []
    ), format_err_msg([], get_palindromes(["pineapple", "watermelon", "pony"]))


if __name__ == "__main__":
    test_valid_triangles_returns_0_when_passed_no_triangles()
    test_valid_triangles_returns_0_when_passed_a_list_with_no_valid_triangles()
    test_valid_triangles_returns_1_when_passed_a_list_with_a_single_valid_triangle()
    test_valid_triangles_returns_2_when_passed_a_list_with_2_valid_and_1_invalid_triangle()
    test_counter_spy_returns_an_empty_list_if_the_only_person_is_a_spy()
    test_counter_spy_returns_a_list_with_all_spies_removed()
    test_counter_spy_returns_a_list_with_names_in_alphabetical_order()
    test_convert_time_string_returns_the_string_unchanged_if_already_within_the_right_format()
    test_convert_time_string_converts_an_afternoon_time_to_the_12_hour_format()
    test_convert_time_string_converts_times_in_the_hour_after_midnight_to_the_12_hour_format()
    test_convert_time_string_returns_the_string_unchanged_if_already_within_the_right_format()
    test_convert_time_string_converts_an_afternoon_time_to_the_12_hour_format()
    test_convert_time_string_converts_times_in_the_hour_after_midnight_to_the_12_hour_format()
    test_get_palindromes_returns_empty_list_when_passed_empty_list()
    test_get_palindromes_identifies_palindromes()
    test_get_palindromes_ignores_non_palindromes()
    test_get_palindromes_returns_empty_list_when_passed_no_palindromes()
