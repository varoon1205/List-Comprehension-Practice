limit = int(input("Enter a value: "))
odds = [i for i in range(limit) if i % 2 != 0]

original_fruits = ["mango", "pear", "blueberry"]
updated_fruits = [f.capitalize() for f in original_fruits]

print(f"Odd numbers under {limit}:", odds)
print("Updated fruits:", updated_fruits)