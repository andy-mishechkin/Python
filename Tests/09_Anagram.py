#!/usr/bin/env python3

import sys

if len(sys.argv) != 3:
    print("You should specify two strings")
    sys.exit(1)

str1 = sys.argv[1]
str2 = sys.argv[2]

# str1 = "codewars"
# str2 = "hackerrank"

print(f"String1: {str1}")
print(f"String2: {str2}")

set1 = set(str1)
set2 = set(str2)

inter_set = set1 & set2
amount_for_anagram = (len(str1) - len(inter_set)) + (len(str2) - len(inter_set))

print(f"Amount for anagram: {amount_for_anagram}")
