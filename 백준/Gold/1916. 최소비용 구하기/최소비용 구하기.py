import heapq
N=int(input())
M=int(input())
city=[[] for _ in range(N+1)]
for _ in range(M):
    s,f,d=map(int,input().split())
    city[s].append((f,d))
start,final=map(int,input().split())

q=[]
distances=[1e20]*(N+1)
distances[start]=0
q.append((0, start))
while q:
    dis,st=heapq.heappop(q)
    if dis > distances[st]: continue
    for f,d in city[st]:
        if dis+d < distances[f]:
            distances[f]=dis+d
            heapq.heappush(q,(dis+d, f))
print(distances[final])