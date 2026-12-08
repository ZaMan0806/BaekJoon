N,M=map(int,input().split())
arr=[]
for _ in range(N): arr.append(list(map(int,input().split())))
for i in range(N):
    for ii in range(1, N):
        arr[i][ii]+=arr[i][ii-1]
for i in range(N):
    for ii in range(1, N):
        arr[ii][i]+=arr[ii-1][i]
for _ in range(M):
    y1,x1,y2,x2=map(int,input().split())
    total=arr[y2-1][x2-1]
    if x1!=1 and y1!=1:
        total-=arr[y1-2][x2-1]
        total-=arr[y2-1][x1-2]
        total+=arr[y1-2][x1-2]
    elif x1==1 and y1>1: total-=arr[y1-2][x2-1]
    elif y1==1 and x1>1: total-=arr[y2-1][x1-2]
    print(total)