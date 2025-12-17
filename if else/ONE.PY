#Get input for salary and age.
# If salary is greater than or equal to 20000 OR age is less than or equal to 25,
# get input for the required loan amount.
# If not, print "You are not eligible for loan."
# If the required loan amount is less than or equal to 50,000,
# print "You are eligible for loan."
# If it is greater than 50,000,
# print "Maximum loan amount is 50000."





salary=int(input("Enter your salary:"))
age=int(input("Enter your age:"))
if(salary>=20000 or age<=25):
    loan=int(input("enter your loan amount:"))
    if(loan>50000):
        print("Maximun loan amount is 50000")
    else:
        print("you are eligible for loan")    
else:        
    print("your not eligible for loan")