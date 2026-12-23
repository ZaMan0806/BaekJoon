T=int(input())
for t in range(T):
    N=int(input())
    arr=[]
    for _ in range(N):
        arr.append(list(map(int,input().split())))
    mx=0
    for i in range(N):
        result=0
        for j in range(N-i):
            result+=arr[j][j+i]
        mx=max(result,mx)
    for i in range(1,N):
        result=0
        for j in range(N-i):
            if j+i>=N: break
            result+=arr[j+i][j]
        mx=max(result,mx)
    print('Case #',end='')
    print(t+1,end='')
    print(': ',end='')
    print(mx)