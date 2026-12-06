def solveProblem():
    with open('data.txt', 'r') as DataFile:
        firstLine = DataFile.readlines()[0]
        #this sorts it out into a dictionary
    resultantDict = {'r':0, 'o':0, 'y':0, 'b':0, 'g':0, 'v':0}
        
    for char in firstLine:
        resultantDict[char] += 1
            
    
            
    repeatingText = 'roygbv'
    endPointer = 0
    curr = 0
    while True:
        if resultantDict[repeatingText[curr]] > 0:
            resultantDict[repeatingText[curr]] -= 1
            endPointer += 6
        else:
            test = 5
            while test >= 1:
                if resultantDict[repeatingText[(curr + test) % 6]] > 0:
                    resultantDict[repeatingText[(curr + test) % 6]] -= 1
                    endPointer += test
                    curr += test
                    curr = curr % 6
                    break
                else:
                    test -= 1
                if test < 1:
                    return endPointer

        maxVal = 0
        for i in repeatingText:
            if resultantDict[i] > maxVal:
                maxVal = resultantDict[i]
        if maxVal == 0: return endPointer
        else:
            print(resultantDict)

print(solveProblem())