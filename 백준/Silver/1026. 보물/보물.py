N=int(input())
s1=list(map(int,input().split()))
s2=list(map(int,input().split()))
result=0
s1.sort()
s2.sort(reverse=True)
for i in range(N):
    result+=s1[i]*s2[i]
print(result)