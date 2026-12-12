temp = float(input("enter tempereature: "))
v= input("enter fahrenheit or celsius c or f: ")
if v == 'c':
    F = (temp * 9/5) + 32
    print("FAHRENHEIT: ", F)
elif v=='f':
    C = (temp - 32) * 5/9
    print("CELSIUS: ", C)
else:
    print("Enter f or c")
