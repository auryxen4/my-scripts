#menu
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
op=(input("Choose your choice of operator 1, 2, 3, 4: "))
a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
if op=='1':
    print(a+b)
elif op=='2':
    print(a-b)
elif op=='3':
    print(a*b)
elif op=='4':
    if b!=0:
        print(a/b)
    else:
        print("Cannot divide by zero.")
else:
    print("invalid operator")
    
