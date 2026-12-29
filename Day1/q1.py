
sentence = input("Enter a sentence: ")
characters = len(sentence)

words = sentence.split()
word_count = len(words)

vowels = "aeiouAEIOU"
vowel_count = 0

for ch in sentence:
    if ch in vowels:
        vowel_count += 1

print("Number of characters:", characters)
print("Number of words:", word_count)
print("Number of vowels:", vowel_count)
