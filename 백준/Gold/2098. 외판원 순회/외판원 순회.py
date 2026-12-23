N=int(input())
W=[list(map(int,input().split())) for _ in range(N)]
dp=[[10**10]*N for _ in range(1<<N)]
dp[1][0]=0
for i in range(1<<N):
    for j in range(N):
        if dp[i][j]==10**10:
            continue
        for k in range(N):
            if W[j][k]==0: continue
            if 1<<k & i > 0: continue
            dp[i|(1<<k)][k]=min(dp[i|(1<<k)][k],dp[i][j]+W[j][k])
result=10**10
for i in range(N):
    if dp[(1<<N)-1][i]==10**10: continue
    if W[i][0]==0: continue
    result=min(result,dp[(1<<N)-1][i]+W[i][0])
print(result)