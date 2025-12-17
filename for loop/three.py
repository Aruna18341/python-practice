#get a input for number a and b
#print the number between a and b
#sample input 8
#             15
# require output : 9
#                  10
#                  11
#                  12
#                  13
#                  14


a=int(input())
b=int(input())
for i in range(a+1,b):
    print(i)