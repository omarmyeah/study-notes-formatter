import re
from collections.abc import Callable
from statistics import quantiles
from sys import argv, exit

def main():
    formatting_options = [
        {"option": "Keep short lines (A good option to keep headings but not long notes)", "function": keep_short_lines},
        {"option": "Remove every other line (Good if every main point/heading has one line of explanation under it.)", "function": every_other_line},
        {"option": "Format numbered headings", "function": remove_numbered_headings},
        {"option": "Remove duplicate capital letters", "function": remove_duplicate_capital_letters}
    ]

    if len(argv) == 2:
        input_filename: str = argv[1]
        output_filename: str = input_filename
    elif len(argv) == 3:
        input_filename: str = argv[1]
        output_filename: str = argv[2]
    else:
        print("Usage: python project.py input-filename output-filename")
        exit(1)

    # prompt user for options
    print(prompt_options([option.get("option") for option in formatting_options]))
    option_index: int = get_int_input(1, len(formatting_options)) - 1

    # route the choice to the function
    process_file_with(input_filename=input_filename, output_filename=output_filename, function=formatting_options[option_index].get("function"))

# keep_short_lines start
def keep_short_lines(contents):
    # get number of quantiles
    print("How many quantiles would you like? (Try bigger values if the output isn't accurate, max. 100)\nIf you don't know what to enter here, 3 is a good option.")
    quantiles = get_int_input(1, 100)

    #get contents in lines
    contents_lines: str = [line for line in contents.split("\n") if line]

    cutoff_value = get_cutoff_length(contents_lines, number_of_quantiles=quantiles)
    contents_lines = remove_strings_bigger_than_value(contents_lines, cutoff_value)

    return "\n".join(contents_lines)


def get_cutoff_length(str_list: list[str], number_of_quantiles: int = 2) -> int:
    str_lengths = map(len, str_list)
    return quantiles(str_lengths, n=number_of_quantiles)[0]

def remove_strings_bigger_than_value(str_list: list[str], value) -> list[str]:
    return [element for element in str_list if len(element) < value]

# keep_short_lines end

# every_other_line start

def every_other_line(contents: str):
    return "\n".join(remove_every_other_element(contents.split("\n")))

def remove_every_other_element(lst: list) -> list:
    # keep odd indexes of a list and remove the rest
    return [element for index, element in enumerate(lst) if index % 2 == 0]

# every_other_line end

# Remove numbered headings
def remove_numbered_headings(contents: str):
    return "\n".join(re.findall(r"\d\. ?(\D[^\n]+)(?:\n|\Z)", contents))

# remove duplication caps
def remove_duplicate_capital_letters(contents: str) -> str:
    return re.sub(r"([A-Z])\1", r"\1", contents)

def prompt_options(options: list[str]) -> int:
    options_prompt = "Welcome to my study notes formatter!\nHere are the formatting options:\n"

    for index, option in enumerate(options):
        options_prompt += (f"{index + 1}. {option}\n")

    options_prompt += "Please choose an option by entering the corresponding number!"
    return options_prompt

def get_int_input(minimum: int, maximum: int) -> int:
    while True:
        try:
            inputted = input("> ")
            inputted = int(inputted)
        except ValueError:
            print(f"Sorry, please enter a valid integer between {minimum} and {maximum}.")
        else:
            return inputted

def process_file_with(input_filename: str, output_filename: str, function: Callable) -> str:
    file_text = ""

    try:
        with open(input_filename) as file:
            file_text += file.read()
    except FileNotFoundError:
            exit(f"Couldn't find {input_filename}")

    text_to_write = function(file_text)

    try:
        with open(output_filename, "w") as file:
            file.write(text_to_write)

    except FileNotFoundError:
        exit(f"Couldn't find {input_filename}")

    print(f"Succesfully processed {input_filename}!")


if __name__ == "__main__":
    main()
