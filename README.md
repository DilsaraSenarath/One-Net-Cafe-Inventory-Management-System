# One Net Cafe: Inventory Management System

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

"One Net Cafe System" is a command-line interface (CLI) application built in Python to manage an internet cafe's hardware inventory and dealer relationships. This project demonstrates foundational programming concepts, including data validation, file handling, custom sorting algorithms, and core CRUD (Create, Read, Update, Delete) operations.

## 🚀 Technical Highlights

* **Data Structures & Algorithms:** Implements custom sorting logic, including a Bubble Sort algorithm to accurately organize selected dealers by geographic location.
* **Robust Input Validation:** Ensures data integrity by strictly validating numerical IDs, enforcing positive quantities/prices, and formatting dates as `YYYY-MM-DD` using structured `try-except` blocks to prevent crashes.
* **File Handling (I/O):** Persists inventory data to an `inventory.txt` file and dynamically loads external supplier data from a `dealers.txt` file.
* **Randomization:** Utilizes Python's `random` module to simulate fair draws when selecting randomized dealers for procurement.

## ⚙️ Features

The system operates via an intuitive text-based menu with the following commands:
* **`AID` (Add Item):** Add new hardware to the inventory with automatic duplicate ID checking.
* **`DID` & `UID` (Delete/Update):** Remove or comprehensively modify existing items in the database.
* **`VID` (View Inventory):** Display the complete inventory in a formatted tabular view, sorted in descending order by Item ID, and calculate the total current inventory value.
* **`SID` (Save Inventory):** Export the current session's inventory data to a text file for safe keeping.
* **`SDD` & `VRL` (Dealer Management):** Randomly select 4 dealers from the supplier list and display them sorted by their location.
* **`LDI` (List Dealer Items):** Search for a specific dealer by name and view their available catalog of items.

## 💻 Usage

To run this program locally:
1. Ensure `inventory.txt` and `dealers.txt` are located in the same root directory as the Python script.
2. Execute the script using Python 3.
3. Follow the on-screen menu prompts to manage the cafe's inventory.
