a = int(input("enter a speed of first cyclist: "))
b = int(input("enter a speed of second cyclist: "))
c = int(input("enter a speed of third cyclist: "))

avg = (a + b + c) / 3
print("avg speed is", avg)

if avg > a and avg > b and avg > c:
    print("average speed is higher than speed of all 3 cyclists")
elif avg > a and avg > b:
    print("average speed is higher than speed of cyclists a and b")
elif avg > a and avg > c:
    print("average speed is higher than speed of cyclists a and c")
elif avg > b and avg > c:
    print("average speed is higher than speed of cyclists a and c")
elif avg > a:
    print("average speed is higher than speed of cyclist a ")
elif avg > b:
    print("average speed is higher than speed of cyclist b ")
elif avg > c:
   print("average speed is higher than speed of cyclist c ")
else:
  print("invalid input")