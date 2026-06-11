#!/usr/bin/env python3
from itertools import permutations

source_string = input("Enter the source string: ")

# Don't work correctly - stopped
def perm1(input_str):
    perm_list = []
    for i in range(len(source_string)):
        lst=list(source_string)
        lst[0], lst[i] = lst[i], lst[0]
        current_string="".join(lst)
        for css_pos in range(len(current_string), 0, -1):
            perm_string = current_string[css_pos:] + current_string[:css_pos]
            if perm_string not in perm_list:
                perm_list.append(perm_string)

    print("\nPermutations from prem1:")
    print(perm_list)

def perm2(input_str):
    print("\nPermutations from prem2:")
    # Генератор множества
    print (list({''.join(x) for x in permutations(input_str)}))

def perm3(input_str):
    # тоже что и perm2 только без генератора
    results = set()  # set - чтобы дубликатов не было
    for x in permutations(input_str):
        results.add(''.join(x))
    return list(results)

perm1(source_string)
perm2(source_string)