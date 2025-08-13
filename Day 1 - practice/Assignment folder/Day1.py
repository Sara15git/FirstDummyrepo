Money =int(input())
Time =(input()) 
if Money>200:
    if int(Time)<=7:
        print("Go to Theme park")
    else:
        print("Go Home")
if Money<200:
    if int(Time)>=7:
        print("Go to ice cream parlour")
    else:
        print("Go to beach")
else:
    print("End")