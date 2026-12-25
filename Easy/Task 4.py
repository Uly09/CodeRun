import sys
from math import comb

N, M = 31, 34

if (2*N - M - 1) % 3 != 0 or (2*M - N - 1) % 3 != 0:
        print(0)
else:
    x = (2*N - M - 1)//3
    y = (2*M - N - 1)//3

    if x >= 0 and y >= 0:
        print(comb(x + y, x))
    else:
        print(0)