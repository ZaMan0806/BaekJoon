from collections import deque
N,M,K,X=map(int,input().split())
m=[[] for _ in range(N+1)]
for _ in range(M):
    a,b=map(int,input().split())
    m[a].append(b)
visited=[False]*(N+1)
result=[]
q=deque()
q.append((X,0))
visited[X]=True
while q:
    n,dis=q.popleft()
    if dis==K:
        result.append(n)
        continue
    for i in m[n]:
        if not visited[i]:
            q.append((i,dis+1))
            visited[i]=True
if len(result)==0: print(-1)
else:
    result.sort()
    for i in result:
        print(i)