import sys
from itertools import combinations
from math import prod

def main():
    n, m = map(int, sys.stdin.readline().split())
    primes = list(map(int, sys.stdin.readline().split()))

    total = 0
    for i in range(1, n+1):
        if i & 1 == 1:
            odd = 1
        else:
            odd = -1
            
        divs = combinations(primes, i)
        divs = list(map(lambda x: prod(x), divs))

        for i in divs:
            total += odd * (m//i)

    print(total)

main()