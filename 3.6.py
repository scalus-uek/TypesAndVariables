import math


def horizonDistance(height):
    return 3.57 * math.sqrt(height)


print(str(horizonDistance(float(input('Give height in meters: ')))) + 'km')


