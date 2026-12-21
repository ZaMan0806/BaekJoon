from collections import deque
move=((1,0),(-1,0),(0,1),(0,-1))
n,m=map(int,input().split())
graph=[]
for _ in range(n):
    graph.append(list(map(int,input().split())))
result=0
width=[]
visited=[[False]*m for _ in range(n)]
for i in range(n):
    for j in range(m):
        if visited[i][j]: continue
        if graph[i][j]==0: continue
        result+=1
        mx=1
        q=deque()
        q.append((i,j))
        visited[i][j]=True
        while q:
            y,x=q.popleft()
            for ny,nx in move:
                if y+ny>=0 and y+ny<n and x+nx>=0 and x+nx<m and not visited[y+ny][x+nx] and graph[y+ny][x+nx]==1:
                    mx+=1
                    q.append((y+ny,x+nx))
                    visited[y+ny][x+nx]=True
        width.append(mx)
print(result)
print(max(width) if len(width)!=0 else 0)