def main():
    n, k = input().split()
    k = int(k)
    m = len(n)

    cur = {n}                     # 0번 교환한 상태
    for _ in range(k):            # 한 층씩 BFS
        nxt = set()               # 이 층 전용 방문 체크
        for s in cur:
            lst = list(s)
            for i in range(m - 1):
                for j in range(i + 1, m):
                    if i == 0 and lst[j] == '0':   # 앞자리가 0이 되면 안 됨
                        continue
                    lst[i], lst[j] = lst[j], lst[i]
                    nxt.add(''.join(lst))
                    lst[i], lst[j] = lst[j], lst[i]  # 원상복구
        cur = nxt
        if not cur:               # 더 이상 교환할 수 없음 (예: 한 자리 수, "10")
            break

    print(max(cur) if cur else -1)

main()