N=int(input())
arr=list(map(int,input().split()))
arr2=[]
for i in range(N):
    arr2.append((arr[i],i))
arr2.sort(key=lambda x: (x[0], x[1]))
result=[0]*N
for i in range(N):
    result[arr2[i][1]]=i
print(*result)