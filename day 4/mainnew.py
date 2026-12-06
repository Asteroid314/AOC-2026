def runBarcodeSolver(barcode):
    for i in range(1, len(barcode)):
        if barcodeSolver(barcode, i): return i
    return len(barcode)

def barcodeSolver(barcode : list, incremental):
    for i in range(incremental):
        colours = set()
        for j in range(i, len(barcode), incremental):
            if barcode[j] != '?':
                colours.add(barcode[j])

        if len(colours) > 1:
            return False
    return True

bigLine = ''
with open('textfile.txt', 'r') as TextFile:
    lines = TextFile.readlines()
    counter = 0
    for line in lines:
        bigLine += line.strip()
print(runBarcodeSolver(bigLine))
print(runBarcodeSolver('rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r'))