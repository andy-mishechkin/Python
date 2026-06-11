#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("You should specify prod number")
    sys.exit(1)

def build_fib_numbers(max_num):
    a, b = 0, 1
    for _ in range(max_num):
        print(a, end=' ')
        a, b = b, a + b

def build_fib_till_max(max_num):
    a, b = 0, 1
    while(b < max_num):
        a, b = b, a + b
        print(a, end=' ')

def prod_fib(prod):
    a, b = 0, 1
    while True:
        c_prod = a * b
        if c_prod == prod:
            print(f"{a}, {b}, true")
            exit(0)
        elif c_prod > prod:
            # b, a = a, b - a # return to previous values
            print(f"{a}, {b}, false")
            exit(0)
        else:
            a, b = b, a + b

try:
    prod = int(sys.argv[1])
except ValueError:
    print(f"Error: '{sys.argv[1]}' is not a valid integer. Cannot convert.")
    exit(1)

#build_fib_numbers(prod)
#build_fib_till_max(prod)
prod_fib(prod)