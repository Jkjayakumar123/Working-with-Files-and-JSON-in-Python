# Name: Jaya Kumar
# Assignment: Working with Files and JSON in Python

import json
import os

file_path = "inventory.json"

# If file does not exist, create it
if not os.path.exists(file_path):
    inventory_data = [
        {
            "title": "The Alchemist",
            "author": "Paulo Coelho",
            "price": 12.99,
            "in_stock": True
        },
        {
            "title": "1984",
            "author": "George Orwell",
            "price": 9.99,
            "in_stock": True
        }
    ]

    with open(file_path, "w") as file:
        json.dump(inventory_data, file, indent=4)

    print("inventory.json created successfully.\n")

# New book to add
new_book = {
    "title": "Atomic Habits",
    "author": "James Clear",
    "price": 14.99,
    "in_stock": True
}
# ---------------------- Task 1 ----------------------
# Read the inventory file
with open("inventory.json", "r") as file:
    inventory = json.load(file)

print("Total number of books:", len(inventory))
# ---------------------- Task 2 ----------------------
# Append new book
inventory.append(new_book)
# Write updated inventory back to file
with open("inventory.json", "w") as file:
    json.dump(inventory, file, indent=4)
# ---------------------- Task 3 ----------------------
# Read updated file again
with open("inventory.json", "r") as file:
    updated_inventory = json.load(file)
# Display book details
for book in updated_inventory:
    print(f"Title: {book['title']} | Author: {book['author']} | Price: ${book['price']:.2f}")