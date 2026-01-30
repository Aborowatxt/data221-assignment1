def list_to_dictionary(list_of_numbers):
    length_of_list = len(list_of_numbers)

    #Sorting the list and get rid of duplicates
    unique_list_of_numbers = sorted(set(list_of_numbers))

    dictionary = {}

    for key in unique_list_of_numbers:    #
        numbers_less_than_count = 0
        for numbers in list_of_numbers:      #To check how many numbers in the list are less than or equal to the key
            if numbers <= key:
                numbers_less_than_count += 1

        percentage = (numbers_less_than_count/length_of_list) *100    #Calculating percentage
        dictionary[key] = f"{percentage:.2f}%"     #Assigning a value to each key

    return dictionary

digits = [8,5,5,7,1,2,4,3,9,5]
result = list_to_dictionary(digits)
print(result)