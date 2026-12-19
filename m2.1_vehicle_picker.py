choice =input("enter your vehicle choice \n (1 : two wheeler) \n (2:  four wheeler) : ")
print("\n")

if choice == "1":
    type = input("enter the vehicle type : \n (1: scooty) \n (2: mountain bike) :  ")
    print("\n")
    if type == "1":
        print("you picked scooty \n top speed is 80km/h \n best for city roads")
    elif type == "2":
        print("you picked mountain bike \n top speed is 40km/h \n best for mountain trails")
    else:
        print("invalid input")       
elif choice == "2":
    type = input("enter the vehicle type : \n (1: sedan) \n (2: suv) :  ")
    print("\n")
    if type == "1":
        print("you picked sedan \n seats 5 passengers \n best for family trips ")
    elif type == "2":
        print("you picked suv \n seats 7 passsengers \n best for offroad adventures")
    else:
        print("invalid input")   
else:
    print("invalid choice")

