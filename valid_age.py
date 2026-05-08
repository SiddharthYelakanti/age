age = int(input("Enter your age:  "))
try:
    if (age>120):
        raise ValueError
    else:
        print("Your age is invalid!")
except ValueError:
    print("Your age is valid!")
    