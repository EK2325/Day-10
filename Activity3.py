a=int(input("Please Enter a number"))

if a>0:
    print("Your Chosen Number is",a)
else:
    print("Invalid Number...")

print("Number From",a,"To 1 are:")
for b in range (a,0,-1):
    print(b)