import math
blacklisted_squares = set()
global_result = 0
#this section just gives the lines
with open('data.txt', 'r') as DataFile:
    lines = DataFile.readlines()

def FindAllPoints(datalines : list[list]): #brute force method to try and find two sets of parallel lines that connect to form a diagonal
    results = []
    for row in range(len(datalines)):
        for datum in range(len(datalines[row])):
            if datalines[row][datum] == '#':
                results.append([row, datum])
    return results

allFoundPoints = FindAllPoints(lines)

def find_fourth_vertice(A, B, C):
    AB = (A[0] - B[0])**2 + (A[1] - B[1])**2
    AC = (A[0] - C[0])**2 + (A[1] - C[1])**2
    BC = (B[0] - C[0])**2 + (B[1] - C[1])**2

    if AB >= AC and AB >= BC:      # AB is diagonal
        return [A[0] + B[0] - C[0],
                A[1] + B[1] - C[1]]

    elif AC >= AB and AC >= BC:    # AC is diagonal
        return [A[0] + C[0] - B[0],
                A[1] + C[1] - B[1]]

    else:                          # BC is diagonal
        return [B[0] + C[0] - A[0],
                B[1] + C[1] - A[1]]

def CanFindTwoVectors(point : list, returnalMethod):
    grad = []
    resultList = []
    for iterationPoint in allFoundPoints:
        if iterationPoint != point: #we do not want to consider the literal same point 
            #the first is gradient, the second is the distance between two points
            
            rise = iterationPoint[0] - point[0]
            run = iterationPoint[1] - point[1]
            distBetweenPoints = math.sqrt(abs((iterationPoint[1]-point[1])**2+(iterationPoint[0]-point[0])**2))
            if run == 0:
                #division by 0 has occurred
                grad.append([-1, distBetweenPoints, iterationPoint[0], iterationPoint[1]])
            else:
                grad.append([rise / run, distBetweenPoints, iterationPoint[0], iterationPoint[1]])
            
    for i in range(len(grad)):
        for j in range(i + 1, len(grad)):
            #print(grad, i, j)
            if (i != j) and ((grad[j][0] == -1 and grad[i][0] == 0) or (grad[j][0] > 0 and grad[i][0] == -1 and grad[j][0] == 0) or (grad[i][0] > 0 and (abs(grad[i][0] * grad[j][0] + 1) < 1e-9))) and grad[i][1] == grad[j][1]:
                fourth_vertex = find_fourth_vertice((point[0], point[1]), (grad[i][2], grad[i][3]), (grad[j][2], grad[j][3]))
                if fourth_vertex in allFoundPoints:
                    resultList.append([(point[0], point[1]), (grad[i][2], grad[i][3]), (grad[j][2], grad[j][3]), (fourth_vertex[0], fourth_vertex[1])])
    if resultList:        
        if returnalMethod == 0:
            return True
        else:
            return resultList 
    else:
        if returnalMethod == 0:
            return False
        else:
            return []
        
def FindAllValidSquares():
    global_result = 0
    for point in allFoundPoints:
        results = CanFindTwoVectors(point, 1)
        if results:
            for result in results:
                sorted_result = tuple(sorted(result))
                if sorted_result not in blacklisted_squares:
                    global_result += 1 
                    blacklisted_squares.add(sorted_result)
                else:
                    pass
    return global_result, len(blacklisted_squares)

print(FindAllValidSquares())