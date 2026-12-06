def RowValidator(row : list):
    hash_positions = []
    for idx, char in enumerate(row):
        if char == '#':
            hash_positions.append(idx)
    #then we need to give a nested array as output that gives all the possible squares in terms of the row of two corners
    result = []
    blacklisted = 0
    while blacklisted < len(hash_positions) - 1:
        for i in hash_positions[blacklisted:]:
            if hash_positions[blacklisted] != i:
                result.append([hash_positions[blacklisted], i])
        blacklisted += 1
        
    return result

def ColumnValidator(column : list[list], dataLines : list[list], columnNumber): #this builds on from the row validator, taking in a 2d array of corners and outputting the ones which are square by going through the corresponding columns
    squareCount = 0
    for square in column:
        difference = square[1] - square[0]
        for idx, line in enumerate(dataLines):
            if idx == columnNumber + difference: #you have reached the correct column
                if line[square[0]] == '#' and line[square[1]] == '#':
                    squareCount += 1
    return squareCount
            
    

def SolutionToThree():
    finalCount = 0
    with open('data.txt', 'r') as DataFile:
        lines = DataFile.readlines()
        for columnNumber, line in enumerate(lines):
            finalCount += ColumnValidator(RowValidator(line), lines, columnNumber)
    return finalCount

print(SolutionToThree())
        
        