#!/usr/bin/python3
# Testscript n verwijden record bij normaal einde.

with open('b_col1', 'r') as fin:
    data = fin.read().splitlines(True)
with open('b_col1', 'w') as fout:
    fout.writelines(data[1:])
