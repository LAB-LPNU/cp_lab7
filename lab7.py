import sys

size = int(input("Enter a matrix size: "))
filler = input("Enter a filler symbol: ")

if len(filler) != 1:
    print("A filler must be a one char string")
    sys.exit(-1)

filler += ' '

matrx = []
for i in range (int(size/2)):
    matrx.append(filler*(i+1))

for i in range (int(size/2)):
    print(matrx[i])

for i in range (int(size/2)):
    print(('  ' * int(size/2)) + matrx[i])
