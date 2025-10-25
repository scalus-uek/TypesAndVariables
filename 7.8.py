###
# A program that prints results of three dice rolls
# and the sum of dice rolled.
#
import random
total = 0

for i in range(3):
    rand = random.randint(1, 6)
    total += rand
    print(f"Dice roll #{i + 1}: {rand}")
print(f"Total: {total}")