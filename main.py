import operation

def menu():
    """
    docstring___menu___
    Prints out the options for the user and takes input from the user.
    Parameter:
        -no parameter
    Return:
        -no return
    """ 

    print("\n")
    print("-------------------------------------------------------------------------")
    print("                           BRJ FURNITURE STORE                           ")
    print("                            Chhauni|Kathmandu                            ")
    print("-------------------------------------------------------------------------")
    print('What would you like to do? : ')
    print("-------------------------------------------------------------------------")
    print('1. || Press 1 to view available furniture.')
    print('2. || Press 2 to sell furniture.')
    print('3. || Press 3 to purchase furniture.')
    print('4. || Press 4 to exit.')
    print("-------------------------------------------------------------------------")

    
continue_loop = True    # Initializes loop 
while continue_loop:

    menu()  # Prints the main menu
    
    option = input('Enter an option: ') # Takes the user input
    print()
    filename = 'info.txt' 
    # Checks user's input and calls the appropriate function
    if option == '1':
        operation.display_info()  # Display the list of available furniture
        print()

    elif option == '2':
        operation.display_info()
        operation.sell_furniture(filename)  # Process selling of furniture
        print()

    elif option == '3':
        operation.display_info()
        operation.purchase_furniture(filename)  # Process purchase of furniture
        print()

    elif option == '4':
        print("Thank you for visiting BRJ Furniture Store.")
        continue_loop = False # Exits the loop

    else:   # Checks for invalid input
        print('Invalid input!!!!!\nPlease select one of the provided options.')
        print("+++++++++++++++++++++++++++++++++++++++++")
        print()
