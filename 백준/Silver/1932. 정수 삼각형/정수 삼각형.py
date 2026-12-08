N=int(input())
arr=[]
for _ in range(N):
    arr.append(list(map(int,input().split())))
dp=[[0]*N for _ in range(N)]
for i in range(N):
    if i==0: dp[0][0]=arr[0][0]
    else:
        for ii in range(i+1):
            if ii==0:
                dp[i][ii]=dp[i-1][ii]+arr[i][ii]
            elif ii==i:
                dp[i][ii]=dp[i-1][ii-1]+arr[i][ii]
            else:
                dp[i][ii]=max(dp[i-1][ii-1],dp[i-1][ii])+arr[i][ii]
print(max(dp[N-1]))