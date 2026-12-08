A,B,C=map(int,input().split())
result=1
while B>0:
    if B & 1:
        result=(result*A)%C
    A=(A**2)%C
    B>>=1
print(result)