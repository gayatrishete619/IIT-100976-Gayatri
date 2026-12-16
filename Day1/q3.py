import csv


total_rows = 0
total_price = 0
above_500 = 0
total_quantity = 0
all_products = []

with open("Products.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        all_products.append(row)
        print(f"ID: {row['ProductID']} | Name: {row['ProductName']} |Category: {row['Category']} | Price: {'price'} | Qty: {'quantity' }")

        total_rows += 1 

        price = float(row['Price'])
        quantity = int(row['Quantity'])

        total_price += price
        total_quantity += quantity


        if price > 500: 
            above_500 += 1; 
print("\nTotal number of rows :",total_rows)
print("product priced above 500:",above_500)

if total_rows > 0:
    avg_price = total_price / total_rows
    print("Average price :",round(avg_price, 2))
else:
    print("No products found")

search_cat = input("\n Enter the category to search :").strip().lower()

print("Products in category:", search_cat)
found = False
for row in all_products:
    if row['Category'].strip().lower == search_cat:
        print("-",row["ProductName"], "-Rs", row['Price'])
        found= True
if not found:
    print("no produt found!")
    
print("Total quantity in stock: ", total_quantity)

