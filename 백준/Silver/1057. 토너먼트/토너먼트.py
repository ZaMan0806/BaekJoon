N,A,B=map(int,input().split())
result=0
while A!=B:
    result+=1
    A=(A+1)//2
    B=(B+1)//2
print(result)