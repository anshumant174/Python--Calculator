print("=========CALCULATOR=========")
print("What do you want to do? ")
print("1. ADD")
print("2. SUBTRACT")
print("3. MULTIPLY")
print("4. DIVIDE")
print('5. EXIT')

i = int(input("Enter the option number you want to do"))
while 1 <= i <= 5:
    if i == 5:
        print("Thankyou!")
        break
    if 1<=i<=4:
        a = float(input('What is the first number?'))
        b = float(input("What is the Second Number?"))
        if i == 1:
            print("The Sum of the Numbers is", a+b)
        elif i == 2:
            print("The Difference od the two numbers is",a-b)
        elif i == 3:
            print("The Product of the two numbers is", a*b)
        elif i== 4:
            print("The Quotient of the two numbers is", a/b)
    print("1. ADD")
    print("2. SUBTRACT")
    print("3. MULTIPLY")
    print("4. DIVIDE")
    print('5. EXIT')
    i = int(input("Enter the option number you want to do"))

else:
    print("Error. Enter a correct option")
    