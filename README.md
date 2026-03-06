# 📚 Python JSON Inventory Manager

**Author:** Jaya Kumar
**Assignment:** Working with Files and JSON in Python

---

# 📖 Project Overview

This project demonstrates how to use **Python file handling and JSON** to manage a simple **book inventory system**.

The program performs the following tasks:

* Creates a JSON file if it does not exist
* Stores book details in JSON format
* Reads inventory data from the JSON file
* Adds a new book to the inventory
* Updates the JSON file
* Displays formatted book information

---

# 🚀 Features

* Automatic JSON file creation
* Read and write JSON data
* Add new records dynamically
* Simple inventory management system
* Clean formatted output

---

# 📂 Project Structure

```
Working-with-JSON/
│
├── jsonassignment.py
├── inventory.json
└── README.md
```

| File             | Description                |
| ---------------- | -------------------------- |
| `jsonassignment.py` | Main Python program        |
| `inventory.json` | Stores book inventory data |
| `README.md`      | Project documentation      |

---

# 🛠 Technologies Used

* **Python 3**
* **JSON Module**
* **OS Module**

---

# ⚙️ How the Program Works

## 1️⃣ Import Required Modules

```python
import json
import os
```

* `json` → Used to read and write JSON files
* `os` → Used to check if a file exists

---

## 2️⃣ Define File Path

```python
file_path = "inventory.json"
```

This variable stores the name of the JSON file where inventory data will be saved.

---

## 3️⃣ Check if File Exists

```python
if not os.path.exists(file_path):
```

If the JSON file does not exist, the program creates it and writes initial book data.

---

## 4️⃣ Initial Inventory Data

```python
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
```

A **list of dictionaries** representing books in the inventory.

---

## 5️⃣ Write Data to JSON File

```python
with open(file_path, "w") as file:
    json.dump(inventory_data, file, indent=4)
```

Writes the inventory data into the JSON file.

---

## 6️⃣ Read JSON File

```python
with open("inventory.json", "r") as file:
    inventory = json.load(file)
```

Loads the JSON data into Python.

---

## 7️⃣ Count Books

```python
print("Total number of books:", len(inventory))
```

Displays the number of books available in inventory.

---

## 8️⃣ Add New Book

```python
new_book = {
    "title": "Atomic Habits",
    "author": "James Clear",
    "price": 14.99,
    "in_stock": True
}
```

Creates a dictionary for a new book.

---

## 9️⃣ Append New Book

```python
inventory.append(new_book)
```

Adds the new book to the inventory list.

---

## 🔟 Update JSON File

```python
with open("inventory.json", "w") as file:
    json.dump(inventory, file, indent=4)
```

Writes the updated inventory back into the JSON file.

---

## 1️⃣1️⃣ Display Book Details

```python
for book in updated_inventory:
    print(f"Title: {book['title']} | Author: {book['author']} | Price: ${book['price']:.2f}")
```

Prints formatted details of each book.

---

# 💻 Example Output

```
Total number of books: 2

Title: The Alchemist | Author: Paulo Coelho | Price: $12.99
Title: 1984 | Author: George Orwell | Price: $9.99
Title: Atomic Habits | Author: James Clear | Price: $14.99
```

---

# ▶️ How to Run the Project

1. Install **Python 3**
2. Clone the repository

```
git clone https://github.com/yourusername/Working-with-JSON.git
```

3. Navigate to the project folder

```
cd Working-with-JSON
```

4. Run the program

```
python assignment7.py
```

---

# 📌 Conclusion

This project demonstrates:

* Python **file handling**
* Working with **JSON data**
* Using **lists and dictionaries**
* Updating and storing structured data

It is a simple example of building a **data storage system using JSON in Python**.

---

⭐ If you like this project, feel free to **star the repository**.
