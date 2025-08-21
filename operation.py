import datetime
import read
import write

def display_info():
    """
    docstring___display_info___
    The function displays the information about the furnitures in a tabular format.
    Parameter:
        -no parameter
    Return:
        -no return
    """ 
    content = read.read_data("info.txt")    # Read data from "info.txt"

    print("--------------------------------------------------------------------------")
    print("ID", "\t", "Manufacturer", "\t \t \t", "Product", "\t", "Quantity", "\t", "Price")
    print("--------------------------------------------------------------------------")
    for key, value in content.items():
        print(key, "\t", value[1], "\t \t", value[2], "\t", value[3], "\t", value[4])
    print("--------------------------------------------------------------------------")


    
def sell_furniture(filename):
    """
    docstring__sell_furniture__
    This function processes the sales of furnitures.
    Parameter:
        -filename: text file
    Return:
        -no return
    """ 
    content = read.read_data("info.txt")  # Reading the current data
    items_to_sell = [] # Creates list to store items to sell

    while True:
        try:
            # Ask user for id of the furniture to sell
            id = int(input("Enter the ID of the furniture you want to buy: "))

            # Id validation
            if id <= 0:
                print("ID must be a positive integer.")
                continue
            if id not in content:
                print("INVALID ID!")
                continue

            # Ask for quantity to sell and validate the quantity
            quantity = int(input("Enter the quantity you want to buy: "))
            if quantity <= 0:
                print("Quantity must be a positive integer.")
                continue
            
            # Get the item details
            item = content[id]
            available_quantity = int(item[3])
            price_per_unit = float(item[4].replace("$", ""))  # Remove '$' from price

            if quantity > available_quantity:
                print("Insufficient stock!")
                continue

            # Append the item to the items list
            items_to_sell.append({
                 
                "name": item[2],
                "quantity": quantity,
                "price_per_unit": price_per_unit
            })

            # Update stock
            item[3] = str(available_quantity - quantity)
            content[id] = item
            with open(filename, "w") as file:
                for key, value in content.items():
                    file.write(",".join(value) + "\n")

            print("Item " + str(item[2]) + " added to the cart.")

            # Ask if the user wants to add more items
            more_items = input("Do you want to add more items? (Y/N): ").upper()
            if more_items != 'Y':
                break

        except ValueError:
            print("Invalid input. Please enter a valid number.")

    # If item has been added to cart, proceed to take user details
    if items_to_sell:
        customer_name = input("Enter your name: ")

        # Ask for shipping details
        delivery = input("Do you want your furniture to be shipped? Please enter 'yes' (y) or 'no' (n): ").lower()
        if delivery == "y" or delivery == "yes":
            location = input("Is the delivery location inside or outside the valley? Please enter 'inside' (i) or 'outside' (o): ").lower()
            if location == "i" or location == "inside":
                shipping_cost = 30
            elif location == "o" or location == "outside":
                shipping_cost = 70
            else:
                print("Invalid location. Please enter 'inside' or 'outside'.")
                shipping_cost = 0
        else:
            shipping_cost = 0
                
        # Generate and print invoice
        write.generate_invoice_sell(customer_name, items_to_sell,  filename, shipping_cost, transaction_type="sell")
        print_invoice_sell(customer_name, items_to_sell, filename, shipping_cost, transaction_type="sell")
    else:
        print("No items were sold.")


def purchase_furniture(filename):
    """
    docstring___purchase_furniture__
    This function processes purchasing of furnitures.
    Parameter:
        -filename : text file
    Return:
        -no return
    """
    content = read.read_data("info.txt")  # Reading the current data
    items_to_purchase = []

    while True:
        # Validate the id given by the user.
        try:
            id = int(input("Enter the ID of the furniture you want to purchase: "))
            if id <= 0:
                print("ID must be a positive integer.")
                continue
            if id not in content:
                print("INVALID ID!")
                continue

            # Ast for quantity of purchase and check if it is valid.
            quantity = int(input("Enter the quantity you want to purchase: "))
            if quantity <= 0:
                print("Quantity must be a positive integer.")
                continue

            # Get the item details
            item = content[id]
            price_per_unit = float(item[4].replace("$", ""))  # Remove '$' from price

            # Append the item to the items list
            items_to_purchase.append({
                "id": id,
                "name": item[2],
                "quantity": quantity,
                "price_per_unit": price_per_unit
            })

            # Update stock
            available_quantity = int(item[3])
            item[3] = str(available_quantity + quantity)
            content[id] = item
            with open(filename, "w") as file:
                for key, value in content.items():
                    file.write(",".join(value) + "\n")

            print("Item " + str(item[2]) + " added to the purchase list.")

            # Ask if the user wants to add more items
            more_items = input("Do you want to add more items? (Y/N): ").upper()
            if more_items != 'Y':
                break

        except ValueError:
            print("Invalid input. Please enter a valid number.")

    # If items have been purchased, take user's name and generate and print invoice.
    if items_to_purchase:
        customer_name = input("Enter the customer's name: ")
        write.generate_invoice_purchase(customer_name, items_to_purchase,  filename, transaction_type="purchase")
        print_invoice_purchase(customer_name, items_to_purchase, filename)
    else:
        print("No items were purchased.")

def print_invoice_sell(customer_name, items, filename, shipping_cost, transaction_type="sell"):
    """
    docstring___print_invoice_sell___
    This function prints invoice for sales transaction.
    Parameters:
        -customer_name : name given by the customer
        -items : list of items and their details
        -filename : text file
        -shipping_cost : shipping cost that has been calculated
        -transaction type: sell
    Return:
        -no return
    """
    # Get the current date and time
    year = str(datetime.datetime.now().year)
    month =str(datetime.datetime.now().month)
    day = str(datetime.datetime.now().day)
    hour = str(datetime.datetime.now().hour)
    minute = str(datetime.datetime.now().minute)
    second = str(datetime.datetime.now().second)
    date_time = year+"-"+month+"-"+day+" "+hour+":"+minute+":"+second
    unique = year+month+day+hour+minute+second
    
    # Calculate total amount and other values
    total_amount = 0
    for item in items:
        total_amount += item["quantity"] * item["price_per_unit"]
    
    vat_amount = total_amount * 0.13
    total_with_vat_and_shipping = total_amount + vat_amount + shipping_cost
    
    # Prepare formatted strings manually
    item_id_width = 10
    item_name_width = 25
    quantity_width = 10
    unit_price_width = 12
    total_width = 12

    # Create header lines
    header = "*****************************************************************\n"
    header += "                         BRJ FURNITURE STORE                     \n"
    header += "                          TRANSACTION INVOICE                    \n"
    header += "*****************************************************************\n"
    header += "Invoice number: " + unique + "\n"
    header += "Date & Time: " + date_time + "\n"
    header += "Customer Name: " + customer_name + "\n"
    header += "Transaction Type: " + transaction_type.capitalize() + "\n"
    header += "-----------------------------------------------------------------\n"
    header += "Item ID" + " " * (item_id_width - len("Item ID")) + \
              "Item Name" + " " * (item_name_width - len("Item Name")) + \
              "Quantity" + " " * (quantity_width - len("Quantity")) + \
              "Unit Price" + " " * (unit_price_width - len("Unit Price")) + \
              "Total\n"
    header += "-----------------------------------------------------------------\n"

    # Create item lines
    item_lines = ""
    for item in items:
        item_id = str(item["id"])
        item_name = item["name"]
        quantity = str(item["quantity"])
        unit_price = "$" + str(item["price_per_unit"])
        total = "$" + str(item["quantity"] * item["price_per_unit"])

        item_line = item_id + " " * (item_id_width - len(item_id)) + \
                    item_name + " " * (item_name_width - len(item_name)) + \
                    quantity + " " * (quantity_width - len(quantity)) + \
                    unit_price + " " * (unit_price_width - len(unit_price)) + \
                    total + "\n"
        item_lines += item_line

    # Create footer lines
    footer = "-----------------------------------------------------------------\n"
    footer += "Total Amount: " + "$" + str(total_amount) + "\n"
    footer += "VAT (13%): " + "$" + str(vat_amount) + "\n"
    footer += "Shipping Cost: " + "$" + str(shipping_cost) + "\n"
    footer += "Total with VAT and Shipping: " + "$" + str(total_with_vat_and_shipping) + "\n"
    footer += "*****************************************************************\n"

    # Print the complete invoice
    print(header + item_lines + footer)

def print_invoice_purchase(customer_name, items, filename, transaction_type="purchase"):
    """
    docstring___print_invoice_purchase___
    This function prints invoice for purchase transaction.
    Parameters:
        -customer_name : name given by the customer
        -items : list of items and their details
        -filename : text file
        -transaction type: sell
    Return:
        -no return
    """
    # Get the current date and time
    year = str(datetime.datetime.now().year)
    month =str(datetime.datetime.now().month)
    day = str(datetime.datetime.now().day)
    hour = str(datetime.datetime.now().hour)
    minute = str(datetime.datetime.now().minute)
    second = str(datetime.datetime.now().second)
    date_time = year+"-"+month+"-"+day+" "+hour+":"+minute+":"+second
    unique = year+month+day+hour+minute+second
    
    # Calculate total amount and other values
    total_amount = 0
    for item in items:
        total_amount += item["quantity"] * item["price_per_unit"]
    
    vat_amount = total_amount * 0.13
    total_with_vat = total_amount + vat_amount 
    
    # Prepare formatted strings manually
    item_id_width = 10
    item_name_width = 25
    quantity_width = 10
    unit_price_width = 12
    total_width = 12

    # Create header lines
    header = "*****************************************************************\n"
    header += "                         BRJ FURNITURE STORE                     \n"
    header += "                          TRANSACTION INVOICE                    \n"
    header += "*****************************************************************\n"
    header += "Invoice number: " + unique + "\n"
    header += "Date & Time: " + date_time + "\n"
    header += "Customer Name: " + customer_name + "\n"
    header += "Transaction Type: " + transaction_type.capitalize() + "\n"
    header += "-----------------------------------------------------------------\n"
    header += "Item ID" + " " * (item_id_width - len("Item ID")) + \
              "Item Name" + " " * (item_name_width - len("Item Name")) + \
              "Quantity" + " " * (quantity_width - len("Quantity")) + \
              "Unit Price" + " " * (unit_price_width - len("Unit Price")) + \
              "Total\n"
    header += "-----------------------------------------------------------------\n"

    # Create item lines
    item_lines = ""
    for item in items:
        item_id = str(item["id"])
        item_name = item["name"]
        quantity = str(item["quantity"])
        unit_price = "$" + str(item["price_per_unit"])
        total = "$" + str(item["quantity"] * item["price_per_unit"])

        item_line = item_id + " " * (item_id_width - len(item_id)) + \
                    item_name + " " * (item_name_width - len(item_name)) + \
                    quantity + " " * (quantity_width - len(quantity)) + \
                    unit_price + " " * (unit_price_width - len(unit_price)) + \
                    total + "\n"
        item_lines += item_line

    # Create footer lines
    footer = "-----------------------------------------------------------------\n"
    footer += "Total Amount: " + "$" + str(total_amount) + "\n"
    footer += "VAT (13%): " + "$" + str(vat_amount) + "\n"
    footer += "Total with VAT: " + "$" + str(total_with_vat) + "\n"
    footer += "*****************************************************************\n"

    # Print the complete invoice
    print(header + item_lines + footer)


