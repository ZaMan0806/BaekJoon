N,M=map(int,input().split())
arr=list(map(int,input().split()))
arr.sort()
result=0
for i in range(N//M):
    result+=arr[N-1-i]-arr[i]
print(result)