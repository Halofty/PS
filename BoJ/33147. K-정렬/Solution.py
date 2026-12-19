import sys
from math import gcd

def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    g = gcd(n, k)
    a = data[2:2 + n]
    for i in range(n):
        if int(a[i]) % g != i % g:
            print("NO")
            return
    print("YES")

main()