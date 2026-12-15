import math

# (features, fruit_name)
train = [
    ((150, 7, 0), 'apple'),
    ((170, 8, 4), 'apple'),
    ((140, 6, 0), 'apple'),
    ((110, 4, 0), 'banana'),
    ((120, 3, 8), 'banana'),
    ((105, 4, 2), 'banana')
]

def predict(item):
    nearest = min(train, key=lambda example: math.dist(example[0], item))
    return nearest[1]

test = [
    ((160, 7.2, 0), 'apple'),
    ((115, 3.9, 0), 'banana'),
    ((130, 4.1, 0), 'apple')
]

correct = 0

for features, real in test:
    guess = predict(features)
    correct += (guess == real)
    print(features, "guess:", guess, "| real:", real)

print("Score:", correct, "of", len(test))