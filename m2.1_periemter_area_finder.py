import math
pi = math.pi

shape = input("enter shape (circle / rectangle) : \n").strip().lower()

if shape == "circle":
    choice = input("what do you want to find? \n area : 1 \n circumference : 2 \n")
    r = int(input("enter radius (cm): "))
    if r < 0:
        print("enter a positive value")
    elif choice == "1":
        result = pi * r ** 2
        int(result)
        print("shape : circle \n operation chosen: area \n result : area is", int(result), "cm")
    elif choice == "2":
        result = 2 * pi * r
        int(result)
        print("shape : circle \n operation chosen: circumference \n result : circumference is", int(result), "cm")
    else:
        print("invalid input")
elif shape == "rectangle":
     choice = input("what do you want to find? \n area : 1 \n perimeter : 2 \n")
     b = int(input("enter breadth (cm): "))
     l = int(input("enter length (cm) : "))
     if b < 0 or l < 0:
         print("enter a postive value")
     elif choice == "1":
        result = l * b
        int(result)
        print("shape : rectangle \n operation chosen: area \n result : area is", int(result), "cm")
     elif choice == "2":
        result = 2 * (l + b)
        int(result)
        print("shape : rectangle \n operation chosen: perimeter \n result : perimeter is", int(result), "cm")
     else:
         print("invalid input")
else:
    print("invalid input")