#Function to calculate the power of the parameters
def exponent_calculator(base,exponent):
    return base**exponent

# Given list of pairs.
pairs = [[5, 2], [3, -1], [4, 3], [2, 0]]
valid_results = []

#argument unpacking
for base,exponent in pairs:
    if exponent >= 0:   #To check positive exponent
        valid_results.append(exponent_calculator(base,exponent))
    else:    #To check negative exponent and skip
        pass

print(valid_results)   #printing final result

