def read_data(filename):
    """
    docstring___read_data___
    This function reads data from a text file and stores it in a dictionary.
    Parameter:
        -filename : the text file
    Returns:
        data : the data dictionary
    """

    file = open(filename, "r")  # Open the text file in read mode
    lines = file.readlines()    #Read each line and store it in lines
    data = {}   # Create the dictionary
    key = 1

    # replacing and splitting using commas
    for line in lines:
        line = line.replace("\n", " ").split(",")
        data[key] = line
        key += 1

    file.close()
    return data
