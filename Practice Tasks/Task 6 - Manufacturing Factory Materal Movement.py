# Factory Material Movement Cost

def minCost(rows, cols, prodR, workC, prodFinal, workFinal, prodCost, workCost):

    ans = 0

    if prodR > prodFinal:
        prodR, prodFinal = prodFinal, prodR

    if workC > workFinal:
        workC, workFinal = workFinal, workC

    for i in range(prodR, prodFinal):
        ans += prodCost[i]

    for i in range(workC, workFinal):
        ans += workCost[i]

    return ans


costRows = [11, 14, 9]
costCols = [6, 5, 8]

answer = minCost(3, 3, 1, 0, 2, 2, costRows, costCols)

print("Material Movement Cost = $", answer)