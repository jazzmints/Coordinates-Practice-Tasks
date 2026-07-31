# ----------------------------------
# Step 1
# Create the function
# ----------------------------------

def minCost(initR, initC, finalR, finalC, costRows, costCols):

    # ----------------------------------
    # Step 2
    # Create a variable named ans
    # ----------------------------------

    ans = 0

    # ----------------------------------
    # Step 3
    # If the starting row is larger,
    # swap the two rows.
    # ----------------------------------

    if initR > finalR:
        initR, finalR = finalR, initR

    # ----------------------------------
    # Step 4
    # If the starting column is larger,
    # swap the columns.
    # ----------------------------------

    if initC > finalR:
        initC, finalC = finalC, initC

    # ----------------------------------
    # Step 5
    # Visit every row.
    # ----------------------------------

    for i in range(initR, finalR):
        
        # Add the row fuel cost.
        ans += costRows[i]

    # ----------------------------------
    # Step 6
    # Visit every column.
    # ----------------------------------

    for i in range(initC, finalC):

        # Add the column fuel cost.
        ans += costCols[i]
    # ----------------------------------
    # Step 7
    # Return the answer.
    # ----------------------------------

    return ans


# ----------------------------------
# Step 8
# Fuel cost for each street
# ----------------------------------

costRows = [3, 4, 6]

# ----------------------------------
# Step 9
# Fuel cost for each avenue
# ----------------------------------

costCols = [2, 5, 4]

# ----------------------------------
# Step 10
# Call the function
# ----------------------------------

answer = minCost( 0, 1, 2, 2, costRows, costCols)

# ----------------------------------
# Step 11
# Display the answer
# ----------------------------------

print("Delivery Fuel Cost = $", answer)