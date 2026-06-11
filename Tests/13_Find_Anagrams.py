#!/usr/bin/env python3

def find_anagrams(word, l):
    l_anagrams = []
    s_set = set(word)
    for i in range(len(l)):
        c_set = set(l[i])
        if s_set == c_set:
            l_anagrams.append(l[i])
    print(f"list of anagrams: {l_anagrams}")

l1 = ['abba', ['aabb', 'abcd', 'bbaa', 'dada']]
l2 = ['racer', ['crazer', 'carer', 'racar', 'caers', 'racer']]
l3 = ['laser', ['lazing', 'lazy',  'lacer']]

find_anagrams(l1[0], l1[1])
find_anagrams(l2[0], l2[1])
find_anagrams(l3[0], l3[1])