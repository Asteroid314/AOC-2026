def solveProblem():
    repeatingText = 'roygbv'
    repeatingTextPointer = 0
    endPointer = 0
    
    with open('data.txt', 'r') as DataFile:
        firstLine = DataFile.readlines()[0]
        
    for idx, character in enumerate(firstLine):
        if repeatingText[repeatingTextPointer] == character:
            repeatingTextPointer += 1
            repeatingTextPointer = repeatingTextPointer % 6
            endPointer += 1
        while repeatingText[repeatingTextPointer] != character:
            repeatingTextPointer = repeatingTextPointer + 1
            repeatingTextPointer = repeatingTextPointer % 6
            endPointer += 1
        print(character, idx)
    return endPointer

print(solveProblem())