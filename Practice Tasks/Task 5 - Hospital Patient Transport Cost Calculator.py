# Hospital Patient Transport Cost


# Missing Part 1
# Create a function named minCost
# Hint:
# A function needs def and parameters


def minCost (startFloor, startWing, endFloor, endWing, costFloors, costWings):


    # Missing Part 2
    # Create a variable to store the answer
    # Hint:
    # The starting value should be zero


    costs = 0


    # Missing Part 3
    # Check if starting floor is bigger than ending floor
    #
    # Hint:
    # Use if statement
    # Swap the two values

    if startFloor > endFloor:
        startFloor, endFloor = endFloor, startFloor

    if startWing > endWing:
        startWing, endWing = endWing, startWing

    # Missing Part 4
    # Check if starting wing is bigger than ending wing
    #
    # Hint:
    # Use if statement
    # Swap column positions



    # Missing Part 5
    # Add floor transportation costs
    #
    # Hint:
    # Use a for loop
    # Use range()
    # Add values from costRows

    for i in range(startFloor, endFloor):
        costs += costFloors[i]


    # Missing Part 6
    # Add wing service costs
    #
    # Hint:
    # Use another for loop
    # Add values from costCols

    for i in range(startWing, endWing):
        costs += costWings[i]
        


    # Missing Part 7
    # Return the final answer
    #
    # Hint:
    # Use return keyword


    return costs



# Create floor costs

costFloors = [15, 10, 20]


# Create wing costs

costWings = [8, 12, 10]



# Missing Part 8
# Call the function
#
# Starting location:
# Floor 0, Wing 1
#
# Destination:
# Floor 2, Wing 2


answer = minCost(0, 1, 2, 2, costFloors, costWings)



# Print result

print("Patient Transport Cost = $", answer)
