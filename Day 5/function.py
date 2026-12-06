def greet(name):
    print(f"Hello {name}")

greet("Mehedy")

# multiple parameter
def summation_of_two_number(a:int, b:int):
    total = a + b
    print(f"The summation of {a} & {b} is: {total}")


summation_of_two_number(10, 20) #Positional Argument

summation_of_two_number(a=10, b=20) #Keyword Argument

summation_of_two_number(b=20,a=10) #Keyword Argument