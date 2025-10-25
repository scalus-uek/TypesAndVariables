###
# Calculation of circle area and circumference
#
import math

# determine radius and PI values
# calculate area
# calculate circumference
# print results

r = float(input("Enter radius: "))
pi = math.pi

print('Area: {:.2f}'.format(pi * (r ** 2)))
print('Circumference: {:.2f}'.format(2 * pi * r))