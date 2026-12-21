import sys
from operator import add

class Seg:
    def __init__(s,a,op,e):
        s.n=n=len(a); s.op=op; s.e=e; s.t=[e]*n+list(a)
        for i in range(n-1,0,-1): s.t[i]=op(s.t[2*i],s.t[2*i+1])
    def set(s,i,x):
        i+=s.n; s.t[i]=x
        while i>1: i>>=1; s.t[i]=s.op(s.t[2*i],s.t[2*i+1])
    def kth(s,k):  # 누적합이 k 이상이 되는 첫 인덱스 (n은 2의 거듭제곱)
        t=s.t; i=1
        while i<s.n:
            if t[2*i]>=k: i=2*i
            else: k-=t[2*i]; i=2*i+1
        return i-s.n

def main():
    data=sys.stdin.buffer.read().split()
    q=int(data[0]); p=1
    N=1<<20                      # 맛 0..1048575 (1..1e6 사용)
    sg=Seg([0]*N,add,0)
    t=sg.t; out=[]
    for _ in range(q):
        if data[p]==b'1':
            b=int(data[p+1]); p+=2
            taste=sg.kth(b)
            out.append(taste)
            sg.set(taste,t[taste+N]-1)
        else:
            b=int(data[p+1]); c=int(data[p+2]); p+=3
            sg.set(b,t[b+N]+c)
    sys.stdout.write('\n'.join(map(str,out))+'\n')

main()