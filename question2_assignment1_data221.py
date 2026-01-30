def nested_dictionary_from_strings(list_of_strings):
    nested_dictionary = {}

    for string in list_of_strings:     #Iterates through every string in the list

        if len(string) % 2 == 0:     #To check the parity of the length of each string
            string_parity = "even"
        else:
            string_parity = "odd"

#           To add new elements to the existing dictionary
        nested_dictionary[string] = {"length": len(string), "parity": string_parity}

    #To return the final dictionary after every string, and it's information has been added
    return nested_dictionary


