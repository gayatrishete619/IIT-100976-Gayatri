numbers = input("Enter the numbers: ")
parts = numbers.split(" ")
even = 0
odd = 0

for numb in parts:
    num = int(numb)
    
    if num%2 == 0:
        even += 1
    else:
        odd += 1

print("Even numbers: ", even)
print("Odd numbers: ", odd)


