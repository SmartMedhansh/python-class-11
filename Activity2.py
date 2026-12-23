# Take Input from user
rows = int(input("Please Enter the total number of Rows: "))
number = 1 # Initialise by 1

print("Floyed's triangle")
#outer loop for number of rows
for i  in range (1, rows + 1):
    #inner loop for number of coloumns
    for j in range (1, i + 1):
        #display result
        print(number, end = '    ')
        number = number + 1
    print()    