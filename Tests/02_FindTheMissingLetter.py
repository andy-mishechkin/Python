#!/usr/bin/env python3

Alphabet = "abcdefghijklmnopqrstuvwxyz"

def FindMissingLetter(sString):
    first_index = Alphabet.find(sString[0])
    last_index = Alphabet.find(sString[len(sString) - 1])
    for i in range(first_index, last_index):
        if not Alphabet[i] in sString:
            return Alphabet[i]
    return None

SourceString = input("Enter the source word: ")
if SourceString in Alphabet:
    print("Source word has no missing letter")
else:
    MissingLetter = FindMissingLetter(SourceString)
    print("Missing letter: " + MissingLetter)
