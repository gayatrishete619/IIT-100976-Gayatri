
import csv

total_rows = 0
above_500 = 0
total_price = 0
total_quantity = 0

products = []

with open("Products.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        products.append(row)

        print("Product:", row["Product"])
        print("Category:", row["Category"])
        print("Price:", row["Price"])
        print("Quantity:", row["Quantity"])
        print("--------------------")

        total_rows += 1

        price = float(row["Price"])
        quantity = int(row["Quantity"])

        total_price += price
        total_quantity += quantity

        if price > 500:
            above_500 += 1

print("Total number of rows:", total_rows)
print("Products above 500:", above_500)

if total_rows > 0:
    average_price = total_price / total_rows
else:
    average_price = 0

print("Average price:", average_price)
print("Total quantity in stock:", total_quantity)

category = input("Enter category to search: ")

print("Products in", category, "category:")

for row in products:
    if row["Category"].lower() == category.lower():
        print(row["Product"])
