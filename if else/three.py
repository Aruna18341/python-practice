# Get input for five subjects marks.
# Add all the marks and find the average.
# If the average mark is less than 35,
# print "Additional class is required."
# Else,
# print "You are good to go."

kannada=int(input("kannada score:"))
English=int(input("english score:"))
Hindi=int(input("hindi score:"))
Science=int(input("science score:"))
Maths=int(input("maths score:"))
Score=(kannada+English+Hindi+Science+Maths)/5
if(Score<35):
    print("Additional classes Required")
else:
    print("you are good to go")    