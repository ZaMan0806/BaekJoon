from collections import deque
A,B=map(int,input().split())
q=deque()
q.append((A, 0))
while q:
    num, result=q.popleft()
    if num==B:
        print(result+1)
        break
    if num*2 > B: continue
    else: q.append((num*2, result+1))
    if num*10+1 > B: continue
    else: q.append((num*10+1, result+1))
else: print(-1)