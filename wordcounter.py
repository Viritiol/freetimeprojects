text = input("Text: ")
sentence = 0
words = text.split()

for c in text:
    if c == "." or c == "?" or c == "!":
        sentence += 1

print("Words: ", len(words))
print("Characters: ", len(text))
print ("Sentences: ", sentence)
