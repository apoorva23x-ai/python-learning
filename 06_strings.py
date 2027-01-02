# Topic: Strings
# String: a sequence of characters written inside quotes.
word = "Python"

# Indexing: get one character by its position.
print(word[0])      # P
print(word[-1])     # n (last character)

# Slicing: get a part of a string [start:stop:step]
print(word[0:3])    # Pyt (stop index is not included)
print(word[2:])     # thon
print(word[:4])     # Pyth
print(word[::-1])   # nohtyP (reversed)

# len(): number of characters
print(len(word))    # 6

# Strings are immutable: they cannot be changed in place.
# word[0] = "J"     # this would give an error

# String methods: built-in functions that work on strings.
text = "  i am learning python  "

# upper() and lower(): change the case of letters.
print(text.upper())
print(text.lower())

# strip(): removes spaces from the start and end.
clean = text.strip()
print(clean)

# title(): capitalizes the first letter of each word.
print(clean.title())

# replace(): replaces one part with another.
print(clean.replace("python", "GenAI"))

# find(): returns the index of the first match, or -1 if not found.
print(clean.find("learning"))

# count(): counts how many times something appears.
print(clean.count("n"))

# split(): breaks a string into a list of words.
words = clean.split()
print(words)

# join(): joins a list of words into one string.
print("-".join(words))