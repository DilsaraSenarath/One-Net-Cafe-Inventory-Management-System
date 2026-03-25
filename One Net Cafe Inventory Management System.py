import random
from datetime import datetime

inventory = []
dealers = []
INVENTORY_FILE = "inventory.txt"
DEALERS_FILE = "dealers.txt"

def add_item():
    """Adds a new item to the inventory."""
    item_id = None
    while True:     #Option to go back to main menu
        item_id_decision = input("(Type BACK to go back to the main menu)\nEnter Item ID(numerical, ex: 001): ")
        if item_id_decision.upper() == "BACK":
            return
        elif len(item_id_decision) == 3:    #Item ID length check
            is_duplicate = False
            for item in inventory:      #Item ID duplicity check
                if item['ID'] == item_id_decision:
                    print('Item ID already exists, please input a different one')
                    is_duplicate = True
                    break
            if is_duplicate:
                continue

            try:        #Item ID value check
                item_id_check = int(item_id_decision)
                if isinstance(item_id_check, int) and item_id_check >= 0:
                    item_id = item_id_decision
                    break
                else:
                    print("Please input a positive numeric for ID")
            except ValueError:
                print("Please input a numeric item ID")
        else:
            print("Invalid input, please try again (Item ID should be 3 digits)")

    name = input("Enter Item Name: ")
    brand = input("Enter Item Brand: ")  # Get item brand
    category = input("Enter Item Category: ")
    while True:     #Quantity value check
        quantity = input("Enter Quantity: ")
        try:
            quantity = int(quantity)
            if isinstance(quantity, int) and quantity > 0:
                break
            else:
                print ("Invalid quantity, please input a positive numeric for quantity.")
        except ValueError:
            print("Invalid input, please input a valid quantity and an integer")

    while True:     #Price value check
        price = input("Enter Price per unit: ")
        try:
            price = float(price)
            if isinstance(price, float) and price > 0:
                break
            else:
                print ("Invalid input, please input a positive numeric")
        except ValueError:
            print("Invalid input, please input a valid price and a number (integer or decimal)")

    while True:     #Date format check
        date_purchased_str = input("Enter Date Purchased (YYYY-MM-DD): ")
        try:
            date_purchased = datetime.strptime(date_purchased_str, '%Y-%m-%d').date()
            break
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")
    #Append item details as a dictionary to a list named inventory
    inventory.append({"ID": item_id, "Name": name, "Brand": brand, "Category": category, "Quantity": quantity, "Price": price, "Date Purchased": date_purchased})
    print("Item added successfully!")

def delete_item():
    """Deletes an item from the inventory based on Item ID."""
    item_id_to_delete = input("Enter Item ID to delete: ")
    for i in range(len(inventory)):     #Compare and delete item IDs in inventory to user input
        if inventory[i]["ID"] == item_id_to_delete:
            del inventory[i]
            print("Item deleted successfully!")
            return
    print("Item not found.")

def update_item():
    """Updates details of an existing item based on Item ID."""
    item_id_to_update = input("Enter Item ID to update: ")
    for item in inventory:
        if item["ID"] == item_id_to_update:
            print("Enter new details (leave blank to keep current):")
            name = input(f"New Name ({item['Name']}): ") or item["Name"]
            brand = input(f"New Brand ({item['Brand']}): ") or item["Brand"] # Update brand
            category = input(f"New Category ({item['Category']}): ") or item["Category"]
            new_quantity = input(f"New Quantity ({item['Quantity']}): ")
            if new_quantity == "":
                quantity = item['Quantity']
            else:   #Quantity value check
                while True:
                    try:
                        quantity = int(new_quantity)
                        if isinstance(quantity, int):
                            break
                    except ValueError:
                        print("Invalid input, please input a valid quantity and an integer")
                        new_quantity = input(f"New Quantity ({item['Quantity']}): ")
            new_price = input(f"New Price ({item['Price']}): ")
            if new_price == "":
                price = item['Price']
            else:   #Price value check
                while True:
                    try:
                        price = float(new_price)
                        if isinstance(price, float):
                            break
                    except ValueError:
                        print("Invalid input, please input a valid price and a number (integer or decimal)")
                        new_price = input(f"New Price ({item['Price']}): ")

            new_date_purchased_str = input(f"New Date Purchased ({item['Date Purchased'].strftime('%Y-%m-%d') if 'Date Purchased' in item else ''} -YYYY-MM-DD): ")
            if new_date_purchased_str == "":
                date_purchased = item.get('Date Purchased') # Keep original if exists
            else:   #Date format check
                while True:
                    try:
                        date_purchased = datetime.strptime(new_date_purchased_str, '%Y-%m-%d').date()
                        break
                    except ValueError:
                        print("Invalid date format. Please use YYYY-MM-DD.")

            item["Name"] = name
            item["Brand"] = brand
            item["Category"] = category
            item["Quantity"] = quantity
            item["Price"] = float(price) if price else item["Price"]
            if date_purchased:
                item["Date Purchased"] = date_purchased
            print("Item updated successfully!")
            return
    print("Item not found.")

def view_inventory():
    """Views the inventory table sorted by Item ID descending and prints the total purchased items."""
    if not inventory:
        print("Inventory is empty.\nReturning to main menu...")
        return
    sorted_inventory = sort_inventory(inventory)    #Calls inventory sorting function
    print("\n--- Inventory (Descending by Item ID) ---")       #Formats the output to be displayed in a table
    print("{:<10} {:<20} {:<15} {:<15} {:<10} {:<10} {:<15}".format("ID", "Name", "Brand", "Category", "Quantity", "Price", "Date Purchased"))
    print("-" * 95)
    total_purchased_value = 0
    for item in sorted_inventory:
        date_str = item["Date Purchased"].strftime('%Y-%m-%d') if 'Date Purchased' in item and item['Date Purchased'] else "N/A"
        print("{:<10} {:<20} {:<15} {:<15} {:<10} {:<10.2f} {:<15}".format(
            item["ID"], item["Name"], item["Brand"], item["Category"], item["Quantity"], item["Price"], date_str
        ))
        total_purchased_value += (item["Quantity"] * item["Price"])
    print("-" * 95)
    print(f"Current Total Inventory Value: {total_purchased_value:.2f}")

def save_inventory():
    """Saves the current inventory to a text file."""
    try:
        with open(INVENTORY_FILE, "w") as f:
            for item in inventory:
                date_str = item["Date Purchased"].strftime('%Y-%m-%d') if 'Date Purchased' in item else ""
                f.write(f"{item['ID']},{item['Name']},{item['Brand']},{item['Category']},{item['Quantity']},{item['Price']},{date_str}\n")
        print(f"Inventory saved to {INVENTORY_FILE}")
    except Exception as error:
        print(f"Error saving inventory: {error}")

def load_dealers():
    """Loads dealer data from a file."""
    try:
        with open(DEALERS_FILE, "r") as f:
            dealers.clear()
            for line in f:
                parts = line.strip().split(',')     #Divide each line into parts
                if len(parts) >= 6 and (len(parts) - 3) % 4 == 0:   #Take first 3 parts as dealer details
                    dealer_name = parts[0]
                    contact_no = parts[1]
                    location = parts[2]
                    items = []
                    for i in range(3, len(parts), 4):   #Take every following part-clusters of 4 as an Item
                        item = {
                            "Name": parts[i],
                            "Brand": parts[i+1],
                            "Price": float(parts[i+2]),
                            "Quantity": int(parts[i+3])
                        }
                        items.append(item)
                    dealers.append({"Name": dealer_name, "ContactNo.": contact_no, "Location": location, "Items": items})
                else:
                    print(f"Skipping invalid line: {line.strip()}")
    except FileNotFoundError:
        print(f"Dealers file '{DEALERS_FILE}' not found. Please add dealer details to it.")
    except Exception as error:
        print(f"Error loading dealers: {error}")

def select_random_dealers():
    """Simulates a random draw and selects four dealers."""
    if len(dealers) < 4:
        print(f"Not enough dealers to select four. Only {len(dealers)} available.")
        return random.sample(dealers, len(dealers))
    selected = random.sample(dealers, 4)
    print("4 Dealers are Selected Randomly")
    return selected

def bubble_sort_dealers_by_location(dealer_list):
    """Sorts a list of dealers by location using bubble sort."""
    n = len(dealer_list)
    for i in range(n-1):
        for j in range(n-i-1):
            if dealer_list[j]["Location"] > dealer_list[j+1]["Location"]:
                dealer_list[j], dealer_list[j+1] = dealer_list[j+1], dealer_list[j]
    return dealer_list

def view_random_dealers():
    """Displays the details of the randomly selected dealers sorted by location using bubble sort."""
    selected_dealers = select_random_dealers()
    if not selected_dealers:
        return
    sorted_dealers = bubble_sort_dealers_by_location(selected_dealers)      #Calls bubble sort function to sort dealers
    print("\n--- Selected Dealers (Sorted by Location) ---")       #Formats the dealers to be shown in a table
    print("{:<20} {:<15} {:<15}".format("Name", "ContactNo.", "Location"))
    print("-" * 50)
    for dealer in sorted_dealers:
        print("{:<20} {:<15} {:<15}".format(dealer["Name"], dealer["ContactNo."], dealer["Location"]))

def display_dealer_items():
    """Displays the items of a given dealer."""
    dealer_name = input("Enter the Name of the dealer to view items: ")
    found_dealer = None
    for dealer in dealers:
        if dealer["Name"].lower() == dealer_name.lower():
            found_dealer = dealer
            break

    if found_dealer:
        print(f"\n--- Items for {found_dealer['Name']} ---")    #Formats items of a dealer to be shown in a table
        if found_dealer["Items"]:
            print("{:<20} {:<15} {:<10} {:<10}".format("Item Name", "Brand", "Price", "Quantity"))
            print("-" * 55)
            for item in found_dealer["Items"]:
                print("{:<20} {:<15} {:<10.2f} {:<10}".format(item["Name"], item["Brand"], item["Price"], item["Quantity"]))
        else:
            print(f"{found_dealer['Name']} has no items.")
    else:
        print(f"Dealer '{dealer_name}' not found.")

def sort_inventory(unsorted_inventory):
    """Sorts the Inventory list of dictionaries by their item IDs (descending) """
    size = len(unsorted_inventory)
    sorted_inventory = unsorted_inventory

    for i in range(size):
        max_index = i
        for j in range(i + 1, size):
            if sorted_inventory[j]['ID'] > sorted_inventory[max_index]['ID']:
                max_index = j
                sorted_inventory[i], sorted_inventory[max_index] = sorted_inventory[max_index], sorted_inventory[i]

    return sorted_inventory


def main():
    """Main function to run the Internet Cafe inventory system."""
    load_dealers()
    while True:
        print("\n--- One Net Cafe System ---")
        print("Type AID for adding item details.")
        print("Type DID for deleting item details.")
        print("Type UID for updating item details.")
        print("Type VID for viewing the items table (descending by item ID.")
        print("Type SID for saving the item details to the text file.")
        print("Type SDD for selecting four dealers randomly.")
        print("Type VRL for displaying the randomly selected dealers (sorted by location).")
        print("Type LDI for displaying the items of a given dealer.")
        print("Type ESC to exit the program.")

        choice = input("Enter your choice: ").upper()

        #Calls relevant functions based on the input
        if choice == "AID":
            add_item()
        elif choice == "DID":
            delete_item()
        elif choice == "UID":
            update_item()
        elif choice == "VID":
            view_inventory()
        elif choice == "SID":
            save_inventory()
        elif choice == "SDD":
            select_random_dealers()
        elif choice == "VRL":
            view_random_dealers()
        elif choice == "LDI":
            display_dealer_items()
        elif choice == "ESC":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()