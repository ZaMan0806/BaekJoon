X=int(input())
N=int(input())
arr=[]
for _ in range(N):
    arr.append(list(map(int,input().split())))
result=0
for i in range(N):
    result+=arr[i][0]*arr[i][1]
if result==X: print('Yes')
else: print('No')