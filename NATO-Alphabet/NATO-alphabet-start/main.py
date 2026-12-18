#TODO 1. Create a dictionary in this format:
#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
import pandas
data = pandas.read_csv("nato_phonetic_alphabet.csv")
# # data_dict = data.to_dict()
dicto = {row.letter: row.code for (index, row) in data.iterrows()}

word = input("Enter a word:").upper()
output = [dicto[letter] for letter in word]
print(output)

