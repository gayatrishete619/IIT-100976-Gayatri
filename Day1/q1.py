text = input("Enter the sentence: ")

numOfCh = len(text)

character = text.split()
numfOfWords = len(character)

vowels = "aeiouAEIOU"
numOfVowels = 0

for ch in text:
    if ch in vowels:
        numOfVowels+=1

print("Number of characters: ",numOfCh)
print("Number of words:", numfOfWords)
print("Number of Vowels: ",numOfVowels)

