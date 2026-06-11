import sys

digits = sys.argv[1]

BigDigits = (
    {'digit_symbol': 0, 'columns': 7, 'rows': ([3,4,5], [2,6], [1,7], [1,7], [1,7], [2,6], [3,4,5])},
    {'digit_symbol': 1, 'columns': 3, 'rows': ([2], [1,2], [2], [2], [2], [2], [1,2,3])},
    {'digit_symbol': 2, 'columns': 5, 'rows': ([2,3,4], [1,5], [1,5], [3], [2], [1], [1,2,3,4,5])},
    {'digit_symbol': 3, 'columns': 5, 'rows': ([2,3,4], [1,5], [5], [3,4], [5], [1,5], [2,3,4])},
    {'digit_symbol': 4, 'columns': 6, 'rows': ([4], [3,4], [2,4], [1,4], [1,2,3,4,5,6],[4], [4])},
    {'digit_symbol': 5, 'columns': 5, 'rows': ([1,2,3,4,5], [1], [1], [1,2,3,4], [5], [1,5], [2,3,4])},
    {'digit_symbol': 6, 'columns': 5, 'rows': ([2,3,4,5], [1], [1], [1,2,3,4], [1,5], [1,5], [2,3,4])},
    {'digit_symbol': 7, 'columns': 7, 'rows': ([1,2,3,4,5], [5], [4], [3], [2], [1], [1])},
    {'digit_symbol': 8, 'columns': 5, 'rows': ([2,3,4], [1,5], [1,5], [2,3,4], [1,5], [1,5], [2,3,4])},
    {'digit_symbol': 9, 'columns': 5, 'rows': ([2,3,4], [1,5], [1,5], [2,3,4,5], [5], [5], [2,3,4])}
)

for rowCount in range(7):
   DigitString = ""
   for digit in range(10):
       if(digits):
            if digit in digits:
                continue 
       digit_symbol = BigDigits[digit]['digit_symbol']
       for column in range(1,(BigDigits[digit]['columns'] + 1)):
           if column in BigDigits[digit]['rows'][rowCount]:
               DigitString += str(digit_symbol)
           else:
               DigitString += " "
       DigitString += "  "
   print(DigitString)