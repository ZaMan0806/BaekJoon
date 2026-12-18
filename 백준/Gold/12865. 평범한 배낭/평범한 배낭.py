N,K=map(int,input().split())
mul_gun=[]
dp=[[0]*(K+1) for _ in range(N)]
for _ in range(N):
    mul_gun.append(list(map(int,input().split())))
if mul_gun[0][0] <= K:
    dp[0][mul_gun[0][0]]=mul_gun[0][1]
for i in range(1, N):
    for j in range(K+1):
        if j<mul_gun[i][0]:
            dp[i][j]=dp[i-1][j]
        else:
            dp[i][j]=max(dp[i-1][j], dp[i-1][j-mul_gun[i][0]]+mul_gun[i][1])
print(max(dp[N-1]))