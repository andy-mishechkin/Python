#!/usr/bin/env python3

import sys

# SourceString = input("Enter the source string: ")
try:
    SourceString = sys.argv[1]
    TargetString = SourceString.upper()
    for i in range(len(TargetString)):
        if TargetString.count(TargetString[i]) == 1:
            TargetString = TargetString.replace(TargetString[i], "(")
        else:
            TargetString = TargetString.replace(TargetString[i], ")")
    print("Target String: " + TargetString)
except IndexError:
    print("usage: 01_duplicate_encoder.py <string>")
