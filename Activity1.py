# Take input
print("Half pyramid pattern of stars(*): ")
n = int(input("enter the number of rows: ") )
# outer loopto handle number of rows
for i in range(n):
    # inner loop to handle number of coloumns
    for j in range(i+1):
      # display result
      print("*  ", end="")
    print()  