#take input from user
rowSize = int(input("enter the number of rows: ") )
if rowSize%2==0: #conditions
    halfDianRow = int(rowSize/2)
else:
    halfDianRow = int(rowSize/2)+1
space = halfDianRow-1
# loop for upper part
for i in range(1, halfDianRow+1): # loop for rows
    for j in range(1, space+1): #loop for rows
        print(end=" ")
    space = space-1
    num = 1
    for j in range(2*i+1):
        print(end=str(num))
    #Incerenting number at each column
    num - num+1
    print() 
    space = 1
    #loop for lower part
for i in range(1, halfDianRow): #loop for rows
    for j in range(1, space+1): #loop for columns
        print(end=" ")
    space = space+1
    num+1
    for j in range(1,2*(halfDianRow-i)):
        print(end=str(num)) #display result
    #Incerementing number at each column
        num = num+1
    print()    