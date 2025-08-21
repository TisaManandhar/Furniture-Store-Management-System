import datetime

def write_data(filename, data):
    """
    docstring___write_data___
    Writes data in the text file.
    Takes data from the dictionary and writes it into the text file.
    Parameters:
        -filename : text file
        -data: data dictionary
    """
    #Open file in write mode
    with open(filename, "w") as file:
        for key, value in data.items(): #Iterate through the items in the dictionary
            file.write(",".join(value) + "\n")  # Convert the list of values into a comma-separated string and write it to the file


def generate_invoice_sell(customer_name, items, filename, shipping_cost, transaction_type="sell"):
    """
    docstring___generate_invoice_sell___
    Generates sales invoice and writes it into a text file.
    Parameters:
        -customer_name : name given by the customer
        -items : list of items and their details
        -filename : text file
        -shipping_cost : the calculated shipping cost.
        -transaction type: sell
    Return:
        -no return
    """
    
    # Get the current date and time
    year = str(datetime.datetime.now().year)
    month = str(datetime.datetime.now().month)
    day = str(datetime.datetime.now().day)
    hour = str(datetime.datetime.now().hour)
    minute = str(datetime.datetime.now().minute)
    second = str(datetime.datetime.now().second)
    date_time = year + "-" + month + "-" + day + " " + hour + ":" + minute + ":" + second
    unique = year + month + day + hour + minute + second

    # Calculate total amount and other values
    total_amount = 0
    for item in items:
        total_amount += item["quantity"] * item["price_per_unit"]

    vat_amount = total_amount * 0.13
    total_with_vat_and_shipping = total_amount + vat_amount + shipping_cost

    # Create a unique filename for the invoice
    invoice_filename = customer_name + "_" + transaction_type + "_invoice_" + unique + ".txt"

    # Open the file to write the invoice
    with open(invoice_filename, "w") as file:
        # Header
        file.write("*****************************************************************\n")
        file.write("                         BRJ FURNITURE STORE                     \n")
        file.write("                          TRANSACTION INVOICE                    \n")
        file.write("*****************************************************************\n")
        file.write("Invoice number: " + unique + "\n")
        file.write("Date & Time: " + date_time + "\n")
        file.write("Customer Name: " + customer_name + "\n")
        file.write("Transaction Type: " + transaction_type.capitalize() + "\n")
        file.write("-----------------------------------------------------------------\n")
        file.write("Item ID   Item Name                Quantity   Unit Price   Total\n")
        file.write("-----------------------------------------------------------------\n")

        # Item lines
        for item in items:
            item_id = str(item["id"])
            item_name = item["name"]
            quantity = str(item["quantity"])
            unit_price = "$" + str(item["price_per_unit"])
            total = "$" + str(item["quantity"] * item["price_per_unit"])

            # Manually handle alignment
            item_id_space = " " * (10 - len(item_id))
            item_name_space = " " * (25 - len(item_name))
            quantity_space = " " * (10 - len(quantity))
            unit_price_space = " " * (12 - len(unit_price))
            total_space = " " * (12 - len(total))

            file.write(item_id + item_id_space + item_name + item_name_space + quantity + quantity_space + unit_price + unit_price_space + total + total_space + "\n")

        # Footer
        file.write("-----------------------------------------------------------------\n")
        file.write("Total Amount: " + "$" + str(total_amount) + "\n")
        file.write("VAT (13%): " + "$" + str(vat_amount) + "\n")
        file.write("Shipping Cost: " + "$" + str(shipping_cost) + "\n")
        file.write("Total with VAT and Shipping: " + "$" + str(total_with_vat_and_shipping) + "\n")
        file.write("*****************************************************************\n")

    print("Invoice generated successfully: " + invoice_filename)

def generate_invoice_purchase(customer_name, items, filename, transaction_type="purchase"):
    """
    docstring___generate_invoice_purchase___
    Generates purchase invoice and writes it into a text file.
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
    month = str(datetime.datetime.now().month)
    day = str(datetime.datetime.now().day)
    hour = str(datetime.datetime.now().hour)
    minute = str(datetime.datetime.now().minute)
    second = str(datetime.datetime.now().second)
    date_time = year + "-" + month + "-" + day + " " + hour + ":" + minute + ":" + second
    unique = year + month + day + hour + minute + second

    # Calculate total amount and other values
    total_amount = 0
    for item in items:
        total_amount += item["quantity"] * item["price_per_unit"]

    vat_amount = total_amount * 0.13
    total_with_vat = total_amount + vat_amount

    # Create a unique filename for the invoice
    invoice_filename = customer_name + "_" + transaction_type + "_invoice_" + unique + ".txt"

    # Open the file to write the invoice
    with open(invoice_filename, "w") as file:
        # Header
        file.write("*****************************************************************\n")
        file.write("                         BRJ FURNITURE STORE                     \n")
        file.write("                          TRANSACTION INVOICE                    \n")
        file.write("*****************************************************************\n")
        file.write("Invoice number: " + unique + "\n")
        file.write("Date & Time: " + date_time + "\n")
        file.write("Customer Name: " + customer_name + "\n")
        file.write("Transaction Type: " + transaction_type.capitalize() + "\n")
        file.write("-----------------------------------------------------------------\n")
        file.write("Item ID   Item Name                Quantity   Unit Price   Total\n")
        file.write("-----------------------------------------------------------------\n")

        # Item lines
        for item in items:
            item_id = str(item["id"])
            item_name = item["name"]
            quantity = str(item["quantity"])
            unit_price = "$" + str(item["price_per_unit"])
            total = "$" + str(item["quantity"] * item["price_per_unit"])

            # Manually handle alignment
            item_id_space = " " * (10 - len(item_id))
            item_name_space = " " * (25 - len(item_name))
            quantity_space = " " * (10 - len(quantity))
            unit_price_space = " " * (12 - len(unit_price))
            total_space = " " * (12 - len(total))

            file.write(item_id + item_id_space + item_name + item_name_space + quantity + quantity_space + unit_price + unit_price_space + total + total_space + "\n")

        # Footer
        file.write("-----------------------------------------------------------------\n")
        file.write("Total Amount: " + "$" + str(total_amount) + "\n")
        file.write("VAT (13%): " + "$" + str(vat_amount) + "\n")
        file.write("Total with VAT: " + "$" + str(total_with_vat) + "\n")
        file.write("*****************************************************************\n")

    print("Invoice generated successfully: " + invoice_filename)
