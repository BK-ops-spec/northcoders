import os
import sys

sys.path.append(os.getcwd())

from test_api.checks import run_test, skip_test, format_err_msg

# DO NOT CHANGE CODE ABOVE THIS LINE
def get_first_item(my_list):
    first_item = my_list[0]
    return first_item


# Do not change tests!


@run_test
def get_first_item_should_return_first_number_item():
    result = get_first_item([1, 2, 3, 4])
    expected = 1
    assert result == expected, format_err_msg(expected, result)


@run_test
def get_first_item_should_return_first_string_item():
    result = get_first_item(["black", "khaki", "cyan"])
    expected = "black"
    assert result == expected, format_err_msg(expected, result)


def split_string(string):
    return list(string)


# Do not change tests!


@run_test
def split_string_should_split_lowercase_string():
    result = split_string("string")
    expected = ["s", "t", "r", "i", "n", "g"]
    assert result == expected, format_err_msg(expected, result)


@run_test
def split_string_should_split_titlecase_string():
    result = split_string("Northcoders")
    expected = ["N", "o", "r", "t", "h", "c", "o", "d", "e", "r", "s"]
    assert result == expected, format_err_msg(expected, result)


def add_bread(person, loaf="granary"):
    person["fave_bread"] = loaf
    return person


# Do not change tests!
@run_test
def add_bread_should_add_favourite_bread_rye():
    result = add_bread({"name": "Joe"}, "rye")
    expected = {"name": "Joe", "fave_bread": "rye"}
    assert result == expected, format_err_msg(expected, result)


@run_test
def add_bread_should_add_favourite_bread_granary():
    result = add_bread({"name": "Paul"}, "granary")
    expected = {"name": "Paul", "fave_bread": "granary"}
    assert result == expected, format_err_msg(expected, result)


@run_test
def add_bread_should_add_default_favourite_bread_granary():
    result = add_bread({"name": "Poonam"})
    expected = {"name": "Poonam", "fave_bread": "granary"}
    assert result == expected, format_err_msg(expected, result)


if __name__ == "__main__":
    get_first_item_should_return_first_number_item()
    get_first_item_should_return_first_string_item()

    split_string_should_split_lowercase_string()
    split_string_should_split_titlecase_string()

    add_bread_should_add_favourite_bread_rye()
    add_bread_should_add_favourite_bread_granary()
    add_bread_should_add_default_favourite_bread_granary()
