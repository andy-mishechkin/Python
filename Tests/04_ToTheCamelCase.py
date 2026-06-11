#!/usr/bin/env python3

import re

def to_camel_case(text):
    l_text = list(text)
    for i in range(len(l_text)):
        if l_text[i] in "_-":
            l_text[i+1] = l_text[i+1].upper()
    new_text = ''.join(l_text)
    new_text = re.sub('[_-]', '', new_text)
    print(new_text)

def to_camel_case2(text):
    for i in range(len(text)):
        if text[i] in "_-":
            text = text.replace(text[i+1], text[i+1].upper(), 1)
    new_text = re.sub('[_-]', '', text)
    print(new_text)


to_camel_case("test_test_gtccffc-hvgvcgc")
to_camel_case2("test_test_gtccffc-hvgvcgc")