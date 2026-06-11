#!/usr/bin/env python3

Array = [1, 2, 4, 6, 0, 4, 6, 7, 0, 7, 6, 0, 32]
print("Source Array: " + str(Array))


def move_zeros1(arr):
    if arr.count(0) > 0:
        for i in range(arr.count(0)):
            arr.remove(0)
            arr.append(0)
    return arr


def move_zeros2(arr):
    arr_without_zeros = list(filter(lambda el: el != 0, arr))
    return arr_without_zeros + [0] * (len(arr) - len(arr_without_zeros))


print("Target array:" + str(move_zeros1(Array)))
print("Target array:" + str(move_zeros2(Array)))