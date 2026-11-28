print("Welcome To Rollercoaster!!!")
height = int(input("What is your height? "))

if height >= 120:
    print("You can ride on the rollercoaster.")
    age = int(input("Enter Your Age: "))
    if age < 12:
        print("You need to pay $5")
    elif age <= 18:
        print("You need to pay $7")
    else:
        print("You need to pay $12")
else:
    print("You can not ride on the rollercoaster, because your height does not matched with the height requirement.")
