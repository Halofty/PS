from math import comb

def four_of_a_kind(n):
    ans = 0
    for i in range(1, n // 4 + 1):
        term = comb(13, i) * comb(52 - 4 * i, n - 4 * i)
        ans += term if i % 2 == 1 else -term
    return ans % 10007

def main():
    n = int(input())
    print(four_of_a_kind(n))

main()