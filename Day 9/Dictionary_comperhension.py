import random

names = ["Mehedy", "Tasfiah", "Rahim", "Karim", "John"]

score_of_subjects = {name: random.randint(1, 100) for name in names}

print(score_of_subjects)

passed = { name:score for (name,score) in score_of_subjects.items() if score >= 60}

print(passed)