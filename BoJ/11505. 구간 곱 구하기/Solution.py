import sys

class Seg:  
    def __init__(s,a,op,e):
        s.n=n=len(a); s.op=op; s.e=e; s.t=[e]*n+list(a)
        for i in range(n-1,0,-1): s.t[i]=op(s.t[2*i],s.t[2*i+1])
    def set(s,i,x):
        i+=s.n; s.t[i]=x
        while i>1: i>>=1; s.t[i]=s.op(s.t[2*i],s.t[2*i+1])
    def query(s,l,r):
        L=R=s.e; l+=s.n; r+=s.n
        while l<r:
            if l&1: L=s.op(L,s.t[l]); l+=1
            if r&1: r-=1; R=s.op(s.t[r],R)
            l>>=1; r>>=1
        return s.op(L,R)


def main():
    data = sys.stdin.buffer.read().split(); it = iter(data)
    n, m, k = int(next(it)), int(next(it)), int(next(it))

    a = [int(next(it)) for _ in range(n)]
    segtree = Seg(a, lambda x, y : x * y % 1000000007, 1)

    out = []

    for _ in range(m+k):
        t, b, c = int(next(it)), int(next(it)), int(next(it))
        if t == 1:
            segtree.set(b-1, c)
        else:
            out.append(segtree.query(b-1, c))

    sys.stdout.write('\n'.join(map(str, out)))

main()