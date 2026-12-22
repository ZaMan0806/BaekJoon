N,M=map(int,input().split())
m=list(map(int,input().split()))
c=list(map(int,input().split()))
sc=sum(c)+1
dp=[[0]*(sc+1) for _ in range(N)]
dp[0][c[0]]=m[0]
for i in range(1,N):
    for j in range(sc):
        if c[i]>j: dp[i][j]=dp[i-1][j]
        else: dp[i][j]=max(dp[i-1][j], dp[i-1][j-c[i]]+m[i])
for i in range(sc):
    for j in range(N):
        if dp[j][i]>=M:
            print(i)
            exit()