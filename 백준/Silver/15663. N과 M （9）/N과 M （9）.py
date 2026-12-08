def bt(result:list):
    if len(result)==M:
        print(*result)
        return
    prev=0
    for i in range(N):
        if visited[i]: continue
        if arr[i]==prev: continue
        visited[i]=True
        result.append(arr[i])
        bt(result)
        prev=arr[i]
        visited[i]=False
        result.pop()

N,M=map(int,input().split())
arr=sorted(list(map(int,input().split())))
visited=[False]*N
bt([])