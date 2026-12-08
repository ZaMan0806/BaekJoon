def bt(result:list, pos:int):
    if len(result)==M:
        print(*result)
        return
    for i in range(pos, len(arr)):
        result.append(arr[i])
        bt(result, i)
        result.pop()

N,M=map(int,input().split())
temp=sorted(list(map(int,input().split())))
arr=[]
for i in temp:
    if i not in arr: arr.append(i)
bt([], 0)