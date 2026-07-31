# Airport_Baggage_Handling_Cost.py


# Step 1: Create the function
def minCost(rows, cols, rackR, switchC, rackEnd, switchEnd, costRack, costSwitch):


    # Missing Line 1
    # Create a variable to store the total cost
    # Hint:
    # Start with zero

    baggageCost = 0


    # Missing Line 2
    # Check if the starting row is bigger than ending row
    # Hint:
    # Use an if statement with >

    if rackR > switchEnd:

        # Missing Line 3
        # Swap the two row positions
        # Hint:
        # Use tuple swapping


        rackR, switchEnd = switchEnd, rackR



    # Missing Line 4
    # Check if starting column is bigger than ending column

    if switchC > rackEnd:


        # Missing Line 5
        # Swap column positions


        switchC, rackEnd = rackEnd, switchC



    # Missing Line 6
    # Travel through conveyor belt rows
    # Hint:
    # Use a for loop and range()

    for i in range(rackR, switchEnd):


        # Missing Line 7
        # Add row cost to total cost

        baggageCost += costSwitch[i]



    # Missing Line 8
    # Travel through terminal columns

    for i in range(switchC, rackEnd):


        # Missing Line 9
        # Add column cost to total cost


        baggageCost += costRack[i]



    # Missing Line 10
    # Return the final answer

    return baggageCost



# Step 2: Create airport cost information

costColumns = [6, 8, 5]

costZones = [4, 7, 9]


# Step 3: Call the function

answer = minCost(
    3,
    3,
    0,
    0,
    2,
    2,
    costColumns,
    costZones
)


# Step 4: Display result

print("Baggage Handling Cost = $", answer)
