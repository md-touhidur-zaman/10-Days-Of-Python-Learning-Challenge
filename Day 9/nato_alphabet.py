import pandas

data = pandas.read_csv("./Day 9/nato_phonetic_alphabet.csv")

# convert_to_dict = data.to_dict()

# print(convert_to_dict)

convert_to_dict = {row.letter:row.code for (index, row) in data.iterrows()}

name = input("Enter your name: ").upper()

converted_list_in_name = [convert_to_dict[letter] for letter in name]

print(converted_list_in_name)

# print(convert_to_dict)


