T=int(input())
for _ in range(T):
    N=int(input())
    arr=[]
    for _ in range(2):
        arr.append(list(map(int,input().split())))
    dp=[[0]*N for _ in range(3)]
    for i in range(N):
        if i==0:
            dp[0][i]=0
            dp[1][i]=arr[0][i]
            dp[2][i]=arr[1][i]
            continue
        dp[0][i]=max(dp[0][i-1], dp[1][i-1], dp[2][i-1])
        dp[1][i]=max(dp[0][i-1], dp[2][i-1])+arr[0][i]
        dp[2][i]=max(dp[0][i-1], dp[1][i-1])+arr[1][i]
    print(max(dp[0][N-1], dp[1][N-1], dp[2][N-1]))