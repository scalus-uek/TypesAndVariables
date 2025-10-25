import math

circumference = float(input('Enter tree circumference in cm: '))
print(f'Tree can be cut down: {circumference/math.pi >= 50}')