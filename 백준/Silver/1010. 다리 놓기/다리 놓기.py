T=int(input())
for _ in range(T):
    N,M=map(int,input().split())
    we=1
    ah_rae1=1
    ah_rae2=1
    for i in range(2,M+1): we*=i
    for i in range(2,M-N+1): ah_rae1*=i
    for i in range(2,N+1): ah_rae2*=i
    print(we//(ah_rae1*ah_rae2))