from collections import deque
N=int(input())
start,end=map(int,input().split())
m=int(input())
tree=[[] for _ in range(N+1)]
for _ in range(m):
    p,s=map(int,input().split())
    tree[p].append(s)
    tree[s].append(p)
q=deque()
q.append((start,0))
visited=[False]*(N+1)
visited[start]=True
while q:
    n,dis=q.popleft()
    if n==end:
        print(dis)
        break
    for i in tree[n]:
        if not visited[i]:
            q.append((i, dis+1))
            visited[i]=True
else: print(-1)