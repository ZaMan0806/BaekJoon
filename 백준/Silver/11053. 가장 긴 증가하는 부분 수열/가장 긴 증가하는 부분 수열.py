N=int(input())
arr=list(map(int,input().split()))
dp=[0]*N
for i in range(N):
    if i==0: dp[0]=1
    else:
        ml=0
        for ii in range(i):
            if arr[ii]<arr[i] and dp[ii]>ml: ml=dp[ii]
        dp[i]=ml+1
print(max(dp))