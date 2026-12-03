# (xa, ya) -> (0, 0)으로 정규화
# 세 점 한직선 위에 있으면 불가

def parallelogram():
    xa, ya, xb, yb, xc, yc = map(int, input().split())

    dx1, dy1, dx2, dy2 = xb-xa, yb-ya, xc-xa, yc-ya

    if dy1 * dx2 == dy2 * dx1:
        return -1

    l1, l2, l3 = (dy1**2 + dx1**2)**0.5, (dy2**2 + dx2**2)**0.5, ((dy1-dy2)**2 + (dx1-dx2)**2)**0.5
    return 2 * (max(l1, l2, l3) - min(l1, l2, l3))
def main():
    print(parallelogram())
main()
