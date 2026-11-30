import random 

random_number_between_0_to_10 = random.randint(0, 10)
print((random_number_between_0_to_10))


random_floating_point_number = random.random() * 10 #the random function gives floating number 0 to 1
print(random_floating_point_number) 


random_floating_number = random.uniform(0, 10)
print(random_floating_number)