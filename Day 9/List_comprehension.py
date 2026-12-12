numbers = [2, 4, 5]

#general if we want to square of each number of list and stay in the new list

new_number_list = []

for number in numbers:
    square_of_number = number * number
    new_number_list.append(square_of_number)

print("General",new_number_list)


#square of number using list comprehension

new_square_of_number_list = [number * number for number in numbers]

print("Using list Comprehension", new_square_of_number_list)