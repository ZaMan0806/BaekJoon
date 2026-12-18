N,M,K=map(int,input().split())
na_guh_nae=[]
for _ in range(N):
    na_guh_nae.append(list(map(int,input().split())))
dp = [[[0]*(K+1) for _ in range(M+1)] for _ in range(N)]
if M>0:
    dp[0][1][0]=na_guh_nae[0][0]
if K>0:
    dp[0][0][1]=na_guh_nae[0][1]
if M>0 and K>0:
    dp[0][1][1]=na_guh_nae[0][2]
for i in range(1, N):
    for ii in range(M+1):
        for iii in range(K+1):
            if ii>0 and iii>0:
                dp[i][ii][iii]=max(dp[i-1][ii][iii], dp[i-1][ii-1][iii]+na_guh_nae[i][0], dp[i-1][ii][iii-1]+na_guh_nae[i][1], dp[i-1][ii-1][iii-1]+na_guh_nae[i][2])
            elif ii>0:
                dp[i][ii][iii]=max(dp[i-1][ii][iii], dp[i-1][ii-1][iii]+na_guh_nae[i][0])
            elif iii>0:
                dp[i][ii][iii]=max(dp[i-1][ii][iii], dp[i-1][ii][iii-1]+na_guh_nae[i][1])
            else:
                dp[i][ii][iii]=dp[i-1][ii][iii]
mx=0
for i in range(M+1):
    for j in range(K+1):
        if dp[N-1][i][j] > mx: mx=dp[N-1][i][j]
print(mx)