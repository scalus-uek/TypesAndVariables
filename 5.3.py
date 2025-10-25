###
# A program that calculates the volume
# and surface area of ​​a cuboid with sides a, b, and c.
# Read the dimensions of the cuboid from the keyboard.
#
a = int(input('a='))
b = int(input('b='))
c = int(input('c='))

volume = a * b * c
surface_area = 2 * a * b + 2 * b * c + 2 * a * c

#for 3 4 5 volume and surface swap (based on task)
print(f'Volume of cuboid ({a}, {b}, {c}): {volume}')
print(f'Surface area of cuboid ({a}, {b}, {c}): {surface_area}')