
#asks for marks obtained in 5 subjects
m1 = int(input("Enter marks obtained in first subject : "))
m2 = int(input("Enter marks obtained in second subject : "))
m3 = int(input("Enter marks obtained in third subject : "))
m4 = int(input("Enter marks obtained in fourth subject : "))
m5 = int(input("Enter marks obtained in fifth subject : "))
total = m1 + m2 + m3 + m4 + m5
#finds average
avg = total / 5

print(avg)

rng = range(0,101)

if avg not in rng:
    print("invalid input")
elif avg in range(91,101):
    print(" your grade is A1")
elif avg in range(81,91):
    print(" your grade is A2")
elif avg in range(71,81):
    print(" your grade is B1")
elif avg in range(61,71):
    print(" your grade is B2")
elif avg in range(51,61):
    print(" your grade is C1")
elif avg in range(41,51):
    print(" your grade is C2")
elif avg in range(33,41):
    print(" your grade is D")   
elif avg in range(21,33):
    print(" your grade is E1")
elif avg in range(0,21):
    print(" your grade is E2")

