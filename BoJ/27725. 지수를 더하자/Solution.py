import sys
def legendre(n: int, p: int) -> int:
    """n!에서 소수 p의 지수"""
    cnt = 0
    while n:
        n //= p
        cnt += n
    return cnt
data = sys.stdin.buffer.read().split()
n = int(data[0])
k = int(data[1 + n])
print(sum(legendre(k, int(p)) for p in data[1:1 + n]))