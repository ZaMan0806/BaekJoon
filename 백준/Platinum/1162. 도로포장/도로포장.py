import sys
input = sys.stdin.readline
import heapq
N,M,K=map(int,input().split())
graph=[[] for _ in range(N+1)]
for _ in range(M):
    start,end,d=map(int,input().split())
    graph[start].append((d, end))
    graph[end].append((d, start))
dists=[[1e20]*(K+1) for _ in range(N+1)]
for i in range(K+1):
    dists[1][i]=0
q=[(0, 1, 0)]
while q:
    d,node,cnt=heapq.heappop(q)
    if d > dists[node][cnt]: continue
    for d2,node2 in graph[node]:
        if d+d2 < dists[node2][cnt]:
            heapq.heappush(q, (d+d2, node2, cnt))
            dists[node2][cnt]=d+d2
        if cnt<K and d < dists[node2][cnt+1]:
            heapq.heappush(q, (d, node2, cnt+1))
            dists[node2][cnt+1]=d
print(min(dists[N]))