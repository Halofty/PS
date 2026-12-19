import sys
from math import gcd, factorial

# 앞에 만든 수 X, + 길이 L인 a -> 새로운 수: X*(10^L) + a -> 나머지: {(X mod k)(10^L mod k) + (a mod k)} mod k




def main():
    n = int(sys.stdin.readline())
    nums = sys.stdin.read().split()
    nums, k = nums[:-1], int(nums[-1])

    mods = [int(s) % k for s in nums]
    pw = [1%k] * 51
    for i in range(1, 51):
        pw[i] = pw[i-1] * 10 % k

    # nxt[i][r]: 나머지 r 뒤에 i번 수를 붙인 뒤 새 나머지
    nxt = [[(r * pw[len(nums[i])] + mods[i]) % k for r in range(k)] for i in range(n)]

    full = (1 << n) - 1
    dp = [[0] * k for _ in range(1 << n)]
    dp[0][0] = 1

    for mask in range(full):

        rs = [(r, v) for r, v in enumerate(dp[mask]) if v]
        if not rs:
            continue
        for i in range(n):
            if mask >> i&1:
                continue
            t = dp[mask | 1 << i]
            nx = nxt[i]
            for r, v in rs:
                t[nx[r]] += v

    p, q = dp[full][0], factorial(n)
    g = gcd(p, q)
    print(f'{p//g}/{q//g}')

main()