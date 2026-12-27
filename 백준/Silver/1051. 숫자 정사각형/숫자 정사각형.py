N,M=map(int,input().split())
arr=[]
for _ in range(N):
    arr.append(input())
mx=0
for j in range(N):
    for k in range(M):
        for a in range(N):
            if j+a>=N or k+a>=M: break
            num=arr[j][k]
            if num==arr[j+a][k]==arr[j][k+a]==arr[j+a][k+a]:
                mx=max(mx,(1+a)**2)
print(mx)