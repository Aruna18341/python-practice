#while loop=a statement that will execute its block of code, 
# as long as its condition remains true
# while 1==1:
#     print("Help!I'm stuck in loop")

# name = ""
# while len(name)==0:
#     name=input("Enter your name:")
#     print("Hello"+name)

name=None
while not name:
    name=input("enter your name:")
    print("Hello"+name)