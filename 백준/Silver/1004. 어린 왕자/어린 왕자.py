T=int(input())
for _ in range(T):
    x1,y1,x2,y2=map(int,input().split())
    N=int(input())
    arr=[]
    for _ in range(N):
        arr.append(list(map(int,input().split())))
    result=0
    for i in range(N):
        cx,cy,r=arr[i]
        if abs(cx-x1)**2 + abs(cy-y1)**2 < r**2 and abs(cx-x2)**2 + abs(cy-y2)**2 < r**2:
            continue
        elif abs(cx-x1)**2 + abs(cy-y1)**2 < r**2 or abs(cx-x2)**2 + abs(cy-y2)**2 < r**2:
            result+=1
    print(result)