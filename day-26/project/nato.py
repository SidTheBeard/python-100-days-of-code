import pandas

alfa = pandas.read_csv("./nato_phonetic_alphabet.csv")
print(alfa)

# Keyword Method with iterrows()
# {new_key:new_value for (index, row) in df.iterrows()}

#TODO 1. Create a dictionary in this format:
# {"A": "Alfa", "B": "Bravo"}
abc = {value.letter: value.code for (key, value) in alfa.iterrows()}
print(abc)
#TODO 2. Create a list of the phonetic code words from a word that the user inputs.
word = input("Enter a word:")
words = [abc[letter.upper()] for letter in word]
print(words)