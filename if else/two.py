#  Get input for score percentage.
# If the percentage is greater than 70,
# get input for name, department, and location,
# then print "You are eligible."
# If not, print "You are not eligible."

score=int(input("score percentage:"))
if(score>70):
    Name=input("Enter your name:")
    Department=input("Enter your department:")
    Location=input("Enter your location")
    print("you are eligible")
else:
    print("you are not eligible")   