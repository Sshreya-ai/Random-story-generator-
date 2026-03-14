import random

subjects = ["A cat", "My friend", "A robot", "The teacher"]
verbs = ["eats", "likes", "builds", "sees"]
objects = ["pizza", "a car", "a computer", "a house"]

subject = random.choice(subjects)
verb = random.choice(verbs)
obj = random.choice(objects)

print(subject, verb, obj)
