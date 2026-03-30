# Task A1 
customer_name = input("Enter customer name: ")
subtotal = 0.0
item_count = 0

while True:
    product_name = input("Enter product name (or 'done' to finish): ")
    
    if product_name.lower() == 'done':
        break
    
    try:
        price = float(input("Enter price: "))
        subtotal += price
        item_count += 1
    except ValueError:
        print("Please enter a valid number for the price.")

print(f"\nCustomer : {customer_name.upper()}")
print(f"Items    : {item_count}")
print(f"Subtotal : {subtotal} KZT")

# Task A2
discount_tier = ""
discount_percent = 0

if subtotal < 3000:
    discount_tier = "No discount"
    discount_percent = 0
elif 3000 <= subtotal < 7000:
    discount_tier = "5% discount"
    discount_percent = 5
else:
    discount_tier = "15% discount"
    discount_percent = 15

discount_amount = subtotal * (discount_percent / 100)
total = subtotal - discount_amount

print("-" * 30)
print(f"Discount tier : {discount_tier}")
print(f"Discount      : {discount_amount} KZT")
print(f"Total         : {total} KZT")

# Task A3 
print(f"\nName uppercase : {customer_name.upper()}")
print(f"Name lowercase : {customer_name.lower()}")
name_length = len(customer_name)
print(f"Name length    : {name_length}")

if name_length > 5:
    print("Long name")
else:
    print("Short name")