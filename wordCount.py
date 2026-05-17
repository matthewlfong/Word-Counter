#Python program to count words, characters, and lines from text input or files, saving time on manual document checks.
#Provides summary statistics, including total words, unique words, and average word length.

import string

def plural(count, word):
    return word if count == 1 else word + "s"

def get_text():
    decision = input("Press 1 to enter text\nPress 2 to enter the name of a txt file\nChoice: ")
    
    if decision == "1": 
        print("You have chosen to enter text! Type DONE when finished.")
        entered = []

        while True:
            enter = input()
            if enter == "DONE":
                break
            entered.append(enter)
        text = "\n".join(entered)
        return text

    elif decision == "2":
        print("You have chosen to enter the name of a txt file")
        file_name = input("Enter a txt file name: ")
        if not file_name.endswith(".txt"):
            print("Please use a .txt file.")
            return None
        
        try:
            with open(file_name, "r") as f:
                return f.read()
        except FileNotFoundError:
            print("File not found.")
            return None

    else:
        print("Invalid input! Please enter 1 or 2.")
        return None

text = get_text()

if text is None:
    print("No valid text provided. Exiting program.")
    exit()

words = text.split()
word_count = len(words)

characters = 0
for word in words:
    characters += len(word)

lines = text.splitlines()
line_length = len(lines)

no_punctuation = [word.strip(string.punctuation) for word in words]
unique_words = len(set(no_punctuation))

length = 0
for word in no_punctuation:
    length += len(word)
result = float(length / word_count)
average = round(result, 1)

print("There are", word_count, plural(word_count, "word"), "\n", 
characters, plural(characters, "character"), "\n",
line_length, plural(line_length, "line"), "\n", 
unique_words, plural(unique_words, "unique word"), "\n", 
"and the average word length is", average)
