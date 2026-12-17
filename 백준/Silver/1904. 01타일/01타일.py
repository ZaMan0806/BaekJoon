N=int(input())
num1,num2=map(int,(1,2))
for i in range(N):
    if i>1:
        tmp=num1
        num1=num2
        num2=tmp+num2
        num1%=15746
        num2%=15746
if N==1: print(1)
else: print(num2%15746)