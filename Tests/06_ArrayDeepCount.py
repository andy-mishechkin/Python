#!/usr/bin/env python3

import collections
import types

arr_list =[ [], [1,2,3], ["x", "y", ["z"]], [1, 2, [3, 4, [5]]] ]
# arr_list =[ ["x", "y", ["z"]], [1, 2, [3, 4, [5]]] ]

def deep_count(arr, startCount):
    arrTotalAmount=startCount
    for i in range(len(arr)):
        if isinstance(arr[i], list):
            arrTotalAmount += 1
            arrTotalAmount = deep_count(arr[i], arrTotalAmount)
        else:
            arrTotalAmount += 1
    return arrTotalAmount

for j in range(len(arr_list)):
    totalDeepCount = deep_count(arr_list[j], 0)
    print(f"Array number: {j}, totalDeepCount value: {totalDeepCount}")

