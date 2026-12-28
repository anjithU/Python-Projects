from itertools import combinations

#bag of things

bag = {1,2,3}

print(2 in bag)

print(7 in bag)

print({1,3} <= bag)

# bag with a closed box inside

box = frozenset({3,5})
A = {1,2,box,4}

print({3,5} <= A)