numbers = [12, 23, 45, 67, 32, 10, 30, 46, 23, 29]

#option 1
print(max(numbers))

#option 2

max_of_numbers = 0

for number in numbers:
    if(number > max_of_numbers):
        max_of_numbers = number

print(max_of_numbers)
