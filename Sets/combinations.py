# Example: ice cream

from itertools import combinations

flavours = ['vanilla','mango','Chocolate']

for order in combinations(flavours ,2):
    print(order)


print()
print()
print()
# Your question: football matches


teams = ["India", "Poland", "Brazil", "Japan"]


for matches in  combinations(teams,2):
    print(matches)

print()
print()
print()


# new example

def subsets(items):
    result = []
    for r in range(len(items) +1):
        for group in combinations(items, 2):
            result.append(set(group))
    return result

fruits = ["apple", "banana", "grape"]
answer = subsets(fruits)
print(answer)
print(len(answer))