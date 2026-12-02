with open("/Users/lacuna/Documents/AOC2026/day1input.txt", "r") as ids_parse:
    contents: list[str] = ids_parse.read().split(sep="\n")
print(contents)

first_most_common_word = ""  # start with something small
first_most_common_word_mult = 1000000000000  # start with something large since we're looking for something small
second_most_common_word = ""
second_most_common_word_mult = 1000000000000
third_most_common_word = ""
third_most_common_word_mult = 1000000000000
# look at every word (one at a time)

contents_dict: dict[str, int] = {}

for ID in contents:
    # Run through all values in the provided list
    multiplicity: int = contents.count(ID)
    contents_dict[ID] = multiplicity
    if multiplicity < first_most_common_word_mult:
        third_most_common_word_mult = second_most_common_word_mult
        third_most_common_word = second_most_common_word
        second_most_common_word_mult = first_most_common_word_mult
        second_most_common_word = first_most_common_word
        first_most_common_word_mult = multiplicity
        first_most_common_word = ID
        print(f"first {first_most_common_word}")
    elif multiplicity < second_most_common_word_mult and ID != first_most_common_word:
        third_most_common_word_mult = second_most_common_word_mult
        third_most_common_word = second_most_common_word
        second_most_common_word_mult = multiplicity
        second_most_common_word = ID
        print(f"second {second_most_common_word}")
    elif (
        multiplicity < third_most_common_word_mult
        and ID != first_most_common_word
        and ID != second_most_common_word
    ):
        third_most_common_word_mult = multiplicity
        third_most_common_word = ID
        print(f"Third {third_most_common_word}")


values = int(first_most_common_word) * int(second_most_common_word) * int(third_most_common_word)
print(values)
