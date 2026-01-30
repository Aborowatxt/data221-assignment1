#Python Program that multiplies consecutive integers starting from 1 until the product first becomes greater than a
#given threshold value.

threshold_value = 100  #Given threshold value, can be changed and code will still run.
product = 1
current_multiplier = 1

#While loop because we don't know how many times integers will multiply till it reaches the threshold value.
while product <= threshold_value:
    product *= current_multiplier
    current_multiplier += 1        #To move on to the next integer


#To find the exceeding integer. Subtract 1 from the current multiplier because it still incremented after product exceeded threshold.
exceeding_integer = current_multiplier - 1


print(f"Final product: {product}")
print(f"Integer that caused product to exceed threshold: {exceeding_integer}")
