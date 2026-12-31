marks = int(input("Enter your marks: "))


if (marks<0 or marks>100):
    print ("not eligible")
elif marks < 75:
    print("Not eligible")
else:
    family_income= int(input("Enter your family income: "))
    if(marks >= 75 and marks<100):
        if(family_income <= 200000):
            print("100% scholarship awarded")
        elif(2000000 > family_income <= 500000):
            print("50% scholarship awarded")
        else: 
            print("No scholarship is awarded")
