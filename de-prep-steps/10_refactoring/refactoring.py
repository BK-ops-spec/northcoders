import os
import sys

sys.path.append(os.getcwd())

from test_api.checks import run_test, skip_test, format_err_msg

# DO NOT CHANGE CODE ABOVE THIS LINE

def triple_nums(nums):
    return [3 * number for number in nums]

# Do not change tests!


@run_test
def triple_nums_should_return_list():
    result = triple_nums([])
    expected = []
    assert isinstance(result, list), format_err_msg(expected, result)


@run_test
def triple_nums_should_return_empty_list_when_passed_empty_list():
    result = triple_nums([])
    expected = []
    assert result == expected, format_err_msg(expected, result)


@run_test
def triple_nums_should_return_list_of_all_numbers_multiplied_by_three():
    result = triple_nums([10, 25, 30, 40])
    expected = [30, 75, 90, 120]
    assert result == expected, format_err_msg(expected, result)

def shout_names(names):
    return [name.upper() + "!" for name in names]


# Do not change tests!


@run_test
def shout_names_should_return_a_list():
    result = shout_names([])
    expected = []
    assert isinstance(result, list), format_err_msg(expected, result)


@run_test
def shout_names_should_return_empty_list_when_passed_empty_list():
    result = shout_names([])
    expected = []
    assert result == expected, format_err_msg(expected, result)


@run_test
def shout_names_should_shout_names():
    result = shout_names(["Carrie", "Diya", "Kyle", "Christian"])
    expected = ["CARRIE!", "DIYA!", "KYLE!", "CHRISTIAN!"]
    assert result == expected, format_err_msg(expected, result)

def is_sweet_enough(food_items):
    return all(food["flavour"] == "sweet" for food in food_items)


# Do not change tests!


@run_test
def is_sweet_enough_should_return_true_when_all_foods_are_sweet():
    result = is_sweet_enough(
        [
            {"name": "chocolate", "flavour": "sweet"},
            {"name": "banana", "flavour": "sweet"},
            {"name": "barfi", "flavour": "sweet"},
        ]
    )
    expected = True
    assert result == expected, format_err_msg(expected, result)


@run_test
def is_sweet_enough_should_return_false_when_no_foods_are_sweet():
    result = is_sweet_enough(
        [
            {"name": "samosa", "flavour": "savoury"},
            {"name": "lemon", "flavour": "sour"},
            {"name": "olive", "flavour": "bitter"},
        ]
    )
    expected = False
    assert result == expected, format_err_msg(expected, result)


@run_test
def is_sweet_enough_should_return_false_when_any_foods_are_not_sweet():
    result = is_sweet_enough(
        [
            {"name": "stollen", "flavour": "sweet"},
            {"name": "cranberries", "flavour": "sour"},
            {"name": "mince pie", "flavour": "sweet"},
        ]
    )
    expected = False
    assert result == expected, format_err_msg(expected, result)


def get_excited(text):
    return text.replace(".", "!")

@run_test
def get_excited_should_return_empty_string_when_passed_empty_string():
    result = get_excited("")
    expected = ""
    assert result == expected, format_err_msg(expected, result)


@run_test
def get_excited_should_return_unchanged_string_when_no_full_stops_present():
    result = get_excited("the quick brown fox jumps over the lazy dog")
    expected = "the quick brown fox jumps over the lazy dog"
    assert result == expected, format_err_msg(expected, result)


@run_test
def get_excited_should_replace_full_stops_with_exclamation_marks_single_full_stop():
    result = get_excited("We're gonna need a bigger boat.")
    expected = "We're gonna need a bigger boat!"
    assert result == expected, format_err_msg(expected, result)


@run_test
def get_excited_should_replace_full_stops_with_exclamation_marks_multiple_full_stops():
    result = get_excited("Woo. Woo. Woo. Who's ready to code?")
    expected = "Woo! Woo! Woo! Who's ready to code?"
    assert result == expected, format_err_msg(expected, result)

def shrek_characters(characters):
    return [character["name"] for character in characters if "Shrek" in character["movie"]]


# Do not change tests!


@run_test
def shrek_characters_should_return_empty_list_when_passed_empty_list():
    result = shrek_characters([])
    expected = []
    assert result == expected, format_err_msg(expected, result)


@run_test
def shrek_characters_should_return_empty_list_when_no_shrek_characters():
    result = shrek_characters(
        [
            {"name": "Cedric Diggory", "movie": "Harry Potter and the Goblet of Fire"},
            {"name": "Elle Woods", "movie": "Legally Blonde"},
            {"name": "Paddington Bear", "movie": "Paddington 2"},
        ]
    )
    expected = []
    assert result == expected, format_err_msg(expected, result)


@run_test
def shrek_characters_should_return_list_of_shrek_characters():
    result = shrek_characters(
        [
            {"name": "Shrek", "movie": "Shrek"},
            {"name": "Lord Farquaad", "movie": "Shrek"},
            {"name": "Magic Mirror", "movie": "Shrek"},
        ]
    )
    expected = ["Shrek", "Lord Farquaad", "Magic Mirror"]
    assert result == expected, format_err_msg(expected, result)


if __name__ == "__main__":
    triple_nums_should_return_list()
    triple_nums_should_return_empty_list_when_passed_empty_list()
    triple_nums_should_return_list_of_all_numbers_multiplied_by_three()

    shout_names_should_return_a_list()
    shout_names_should_return_empty_list_when_passed_empty_list()
    shout_names_should_shout_names()

    is_sweet_enough_should_return_true_when_all_foods_are_sweet()
    is_sweet_enough_should_return_false_when_no_foods_are_sweet()
    is_sweet_enough_should_return_false_when_any_foods_are_not_sweet()

    get_excited_should_return_empty_string_when_passed_empty_string()
    get_excited_should_return_unchanged_string_when_no_full_stops_present()
    get_excited_should_replace_full_stops_with_exclamation_marks_single_full_stop()
    get_excited_should_replace_full_stops_with_exclamation_marks_multiple_full_stops()

    shrek_characters_should_return_empty_list_when_passed_empty_list()
    shrek_characters_should_return_empty_list_when_no_shrek_characters()
    shrek_characters_should_return_list_of_shrek_characters()
