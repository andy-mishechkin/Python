#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("You should specify source string")
    sys.exit(1)

p_str = sys.argv[1]
l_par_pos = p_str.find("(")
r_par_pos = p_str.find(")")

if(l_par_pos < r_par_pos):
    is_valid = 0
    for char in p_str:
        if char == "(": is_valid += 1
        elif char == ")": is_valid -= 1
else:
    is_valid = 1
    
if is_valid == 0: 
    print("Parentheses are valid")
else: 
    print("Parentheses are invalid") 
