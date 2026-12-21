import sys

def main():
    n = int(sys.stdin.readline())
    M = 100000
    r = 1
    c2 = c5 = 0
    for i in range(2, n + 1):
        while i % 2 == 0:
            i //= 2
            c2 += 1
        while i % 5 == 0:
            i //= 5
            c5 += 1
        r = r * i % M
    r = r * pow(2, c2 - c5, M) % M

    print(f"{r:05d}" if n >= 9 else r)

main()