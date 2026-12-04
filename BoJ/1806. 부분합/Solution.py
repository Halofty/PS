
def main():
    n, s = map(int, input().split())
    arr = list(map(int, input().split()))

    prefix_sum = [0] * n
    prefix_sum[0] = arr[0]
    for i in range(1, n):
        prefix_sum[i] = arr[i] + prefix_sum[i-1]
    ptr1, ptr2 = 0, 0

    INF = n + 1
    ans = INF
    while ptr2 < n:
        cur = prefix_sum[ptr2] - (prefix_sum[ptr1 - 1] if ptr1 > 0 else 0)
        if cur >= s:
            ans = min(ans, ptr2 - ptr1 + 1)
            ptr1 += 1  
        else:
            ptr2 += 1  

    print(ans if ans != INF else 0)

    
main()