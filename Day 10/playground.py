def add(*args):
    sum = 0
    for n in args:
        sum += n
    return sum

result = add(1, 2, 3, 4, 5)

print(result)


def calculator(**kwargs):

    for(key, value) in kwargs.items():
        print(key)
        print(value)

calculator(add = 2, multiply = 3)
