#!/usr/bin/env python3

def sum_of_pairs(l, sum_pairs):
    begin_of_l = 0
    last_sec_index = len(l)
    while(begin_of_l < len(l)):
        for i in range(begin_of_l + 1, len(l)):
            s = l[begin_of_l] + l[i]
            if s == sum_pairs:
                print(f"Found in: {l}, Pair: {[l[begin_of_l], l[i]]}")
                if i < last_sec_index:
                    last_sec_index = i
                    pair = [l[begin_of_l], l[i]]
        begin_of_l += 1
    if 'pair' in locals():
        print(f"Final pair: {pair}")
    else:
        print(f"{l}, No pair")

def sum_of_pairs2(l, sum_pairs):
    l_filter = lambda x, y, s: s == (x + y)
    begin_of_l = 0
    last_sec_index = len(l)
    while(begin_of_l < len(l)):
        for i in range(begin_of_l + 1, len(l)):
            if l_filter(l[begin_of_l], l[i], sum_pairs):
                print(f"Found in: {l}, Pair: {[l[begin_of_l], l[i]]}")
                if i < last_sec_index:
                    last_sec_index = i
                    pair = [l[begin_of_l], l[i]]
        begin_of_l += 1
    if 'pair' in locals():
        print(f"Final pair: {pair}")
    else:
        print(f"{l}, No pair")

l1 = [1, 4, 8, 7, 3, 15]
l2 = [1, -2, 3, 0, -6, 1]
l3 = [20, -13, 40]
l4 = [1, 2, 3, 4, 1, 0]
l5 = [10, 5, 2, 3, 7, 5]
l6 = [4, -2, 3, 3, 4]
l7 = [0, 2, 0]
l8 = [5, 9, 13, -3]

print("\n------- Sum_Of_Pairs -----------")
sum_of_pairs(l1, 8)
sum_of_pairs(l2, -6)
sum_of_pairs(l3, -7)
sum_of_pairs(l4, 2)
sum_of_pairs(l5, 10)
sum_of_pairs(l6, 8)
sum_of_pairs(l8, 10)

print("\n------- Sum_Of_Pairs_2 -----------")
sum_of_pairs2(l1, 8)
sum_of_pairs2(l2, -6)
sum_of_pairs2(l3, -7)
sum_of_pairs2(l4, 2)
sum_of_pairs2(l5, 10)
sum_of_pairs2(l6, 8)
sum_of_pairs2(l8, 10)