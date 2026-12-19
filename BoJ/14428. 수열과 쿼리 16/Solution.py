import sys

class Seg:
    def __init__(s, a, op, e):
        s.n=n=len(a); s.op=op; s.e=e; s.t=[e]*n + list(a)
        for i in range(n-1, 0, -1):
            s.t[i] = s.op(s.t[i*2], s.t[2*i+1])
    def set(s, i, x):
        i+=s.n; s.t[i]=x
        while i>1: 
            i>>=1
            s.t[i] = s.op(s.t[i*2], s.t[2*i+1])
    def query(s, l, r):
        L = R = s.e
        l += s.n
        r += s.n

        while l < r:
            if l&1: L=s.op(L, s.t[l]); l+=1
            if r&1: r-=1; R=s.op(s.t[r], R)
            l>>=1; r>>=1
        return s.op(L, R)

def main():
    n = int(sys.stdin.readline())
    arr = list(map(int, sys.stdin.readline().split()))
    sg = Seg([(v, i) for i, v in enumerate(arr)], min, (int(1e9), int(1e9))) 
    qno = int(sys.stdin.readline())
    for _ in range(qno):
        query, a, b= map(int, sys.stdin.readline().split())
        if query == 1:
            sg.set(a-1, (b,a-1))
        else:
            print(sg.query(a-1, b)[1] + 1)

main()