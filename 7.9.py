import random
rand = random.randint(1, 6)

print(f'Dice Rolled: {rand}')
print(f'Special Number (1 or 6): {rand == 1 or rand == 6}')