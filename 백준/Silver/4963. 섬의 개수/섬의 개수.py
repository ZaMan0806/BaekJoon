from collections import deque
move=((-1,0),(1,0),(0,-1),(0,1),(1,1),(1,-1),(-1,1),(-1,-1))
while True:
    w,h=map(int,input().split())
    if w==0 and h==0: break
    m=[]
    for _ in range(h):
        m.append(list(map(int,input().split())))
    visited=[[False]*w for _ in range(h)]
    result=0
    for y in range(h):
        for x in range(w):
            if visited[y][x]: continue
            if m[y][x]==0: continue
            result+=1
            q=deque()
            q.append((y,x))
            visited[y][x]=True
            while q:
                ny,nx=q.popleft()
                for my,mx in move:
                    if ny+my>=0 and ny+my<h and nx+mx>=0 and nx+mx<w and m[ny+my][nx+mx]==1 and not visited[ny+my][nx+mx]:
                        q.append((ny+my, nx+mx))
                        visited[ny+my][nx+mx]=True
    print(result)