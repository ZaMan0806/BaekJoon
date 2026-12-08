N=int(input())
arr=list(map(int,input().split()))
dp1=[0]*N
dp2=[0]*N
for i in range(N):
    if i==0:
        dp2[N-1]=1
        dp1[0]=1
        continue
    mx=0
    for ii in range(i):
        if arr[ii]<arr[i] and dp1[ii]>mx: mx=dp1[ii]
    dp1[i]=mx+1
    mx=0
    for ii in range(i):
        if arr[N-1-ii]<arr[N-1-i] and dp2[N-1-ii]>mx: mx=dp2[N-1-ii]
    dp2[N-1-i]=mx+1
mx=0
for i in range(N):
    mx=max(mx,dp1[i]+dp2[i])
print(mx-1)