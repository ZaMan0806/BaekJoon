def before_we(n:int):
    if n==-1: return
    print(chr(n+65),end='')
    before_we(tree[n][0])
    before_we(tree[n][1])

def mid_we(n:int):
    if n==-1: return
    mid_we(tree[n][0])
    print(chr(n+65),end='')
    mid_we(tree[n][1])

def after_we(n:int):
    if n==-1: return
    after_we(tree[n][0])
    after_we(tree[n][1])
    print(chr(n+65),end='')

N=int(input())
tree=[[-1,-1] for _ in range(N)]
for _ in range(N):
    mid,ln,rn=input().split()
    if ln!='.': tree[ord(mid)-65][0]=ord(ln)-65
    if rn!='.': tree[ord(mid)-65][1]=ord(rn)-65
before_we(0)
print()
mid_we(0)
print()
after_we(0)