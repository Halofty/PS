import math
n, m, k = map(int,input().split())

print(min(int(math.log2(k) + m), int(math.log2(n))))