###
# A program that calculates
# how many letters are between two given letters
#
first = input('Enter first letter: ')
last = input('Enter last letter: ')
first_letter_code = ord(first)
last_letter_code = ord(last)
diff = (last_letter_code - first_letter_code)
number_of_letters = abs(diff - 1 if diff > 1 else 0)
print(f'Between {first} and {last} is {number_of_letters} letters')