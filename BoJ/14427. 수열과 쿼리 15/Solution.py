import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    size = 1
    while size < n:
        size *= 2

    INF = (10**18, 0)
    tree = [INF] * (2 * size)
    for i in range(n):
        tree[size + i] = (int(data[1 + i]), i + 1)
    for k in range(size - 1, 0, -1):
        l, r = tree[2 * k], tree[2 * k + 1]
        tree[k] = l if l <= r else r

    m = int(data[1 + n])
    p = 2 + n
    out = []
    for _ in range(m):
        if data[p] == b'1':
            i, v = int(data[p + 1]), int(data[p + 2])
            p += 3
            k = size + i - 1
            tree[k] = (v, i)
            k >>= 1
            while k:
                l, r = tree[2 * k], tree[2 * k + 1]
                tree[k] = l if l <= r else r
                k >>= 1
        else:
            p += 1
            out.append(str(tree[1][1]))

    sys.stdout.write("\n".join(out) + "\n")

main()