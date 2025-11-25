import pandas

data = pandas.read_csv("nato_phonetic_alphabet.csv")

new_dictionary = {row.letter: row.code for (index, row ) in data.iterrows()}


user_name = input("Please insert your name: ").upper()

output_list = [new_dictionary[letter] for letter in user_name]
print(output_list)