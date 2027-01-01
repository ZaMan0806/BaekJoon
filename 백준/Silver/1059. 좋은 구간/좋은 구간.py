L=int(input())
S=list(map(int,input().split()))
N=int(input())
S.append(0)
S.sort()
for i in range(L):
    if N==S[i] or N==S[i+1]:
        print(0)
        break
    if S[i]<=N<=S[i+1]:
        print((S[i+1]-N-1)*(N-S[i])+(N-S[i]-1))
        break