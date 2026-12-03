x=int(input("Enter first number: "))
y=int(input("Enter second number: "))
z=int(input("Enter third number: "))
if x >= y:
    if x >= z:
        Largest = x
    else:
        Largest =z
else:
 if y >= z:
    Largest =y
 else:
    Largest =z
print(f"largest = {Largest} (among {x},{y},{z})")