# 2종류 / 1개: 2/2, 2개: 1/2확률-> 2/1개 -> 1 + 2 = 3개
# N종류 / 1개: N/N, 2개: N/N-1개, 3개: N/N-2, ... N개: N/1개

def starflower():
    n = int(input())
    total = 0
    for i in range(1, n+1):
        total += 1/i
    return total * n

print(starflower())