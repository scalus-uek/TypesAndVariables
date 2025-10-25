###
# A program that prints a university abbreviation
#
university = "Krakow University of Economics"
parts = university.split( )

abbr = ''
for part in parts:
    if part[0].isupper():
        abbr += part[0]
print(abbr)