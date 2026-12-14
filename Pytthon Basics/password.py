import random
import string
l = int(input("enter random length: "))
char = string.ascii_letters + string.digits
password =""
for _ in range(l):
    password = password+random.choice(char)

print("generated passowrd: " , password)
