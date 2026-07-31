# ==========================================
# Warehouse Robot Travel Cost Calculator
# ==========================================

# Position 1
# Create the function below.
def minCost(initR, initC, finalR, finalC, costRows, costCols):

    # Position 2
    # Create a variable that stores the total travel cost.
    ans = 0

    # Position 3 (MISSING)
    # Hint:
    # If the starting row is larger than the ending row,
    # swap both values.
    # Missing: 2 lines
    if initR > finalR:
        initR, finalR = finalR, initR


    # Position 4 (MISSING)
    # Hint:
    # Do the same comparison for the columns.
    # Missing: 2 lines
    if initC > finalC:
        initC, finalC = finalC, initC
        

    # Position 5
    # Add the row travel costs.
    for i in range(initR, finalR):
        ans += costRows[i]

    # Position 6
    # Add the column travel costs.
    for i in range(initC, finalC):
        ans += costCols[i]

    # Position 7
    # Return the final travel cost.
    return ans


# ==========================================
# Main Program
# ==========================================

# Position 8
# Cost for each warehouse aisle.
costRows = [8, 6, 10]

# Position 9
# Cost for each shelf section.
costCols = [5, 7, 9]

# Position 10 (MISSING)
# Hint:
# Call the function and store the result
# inside a variable named answer.
# Missing: 1 line
answer = minCost(0, 0, 2, 2, costRows, costCols)

# Position 11
print("Robot Travel Cost = $", answer)

#Extra