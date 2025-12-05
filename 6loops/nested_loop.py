#nested loop = the inner loop will finish all of its iterations before finishing one iteration of the outer loop
# or A loop inside a another loop

rows=int(input("How many rows?:"))
colums=int(input("How many colums?:"))
symbol=input("Enter a symbol to use:")

for i in range(rows):
    for j in range(colums):
       print(symbol, end="")    
    print()   