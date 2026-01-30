import math     #Import math module, to gain access to pi(for calculations)

pi = math.pi

#Helper function to calculate area of circle
def area_of_circle_calculator(radius_of_circle):
    area = pi * (radius_of_circle**2)
    return area


def circle_area_coverage(radius_of_circle1, radius_of_circle2):
    #Using helper function to calculate area
    area_of_circle1 = area_of_circle_calculator(radius_of_circle1)
    area_of_circle2 = area_of_circle_calculator(radius_of_circle2)

    #Determining which area is larger, for percentage calculation
    if area_of_circle1 > area_of_circle2:
        larger_area = area_of_circle1
        smaller_area = area_of_circle2
    else:
        larger_area = area_of_circle2
        smaller_area = area_of_circle1

    #Calculation of percentage
    area_coverage_percentage = smaller_area/larger_area *100

    #Validating radius inputs.
    if radius_of_circle1 <= 0:
        radius1_valid =  False
    else:
        radius1_valid = True

    if radius_of_circle2 <= 0:
        radius2_valid = False
    else:
        radius2_valid = True

    #Executing code if both the radii are valid inputs.
    if radius1_valid and radius2_valid:
        return f"Smaller circle covers {area_coverage_percentage:.2f}% of the larger circle."
    else:
        return "Invalid input. radius must be a positive integer"





