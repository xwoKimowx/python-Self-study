N,M = map(int,input("輸入 N & M :").split())
a=[]
for i in range(N):
    b=list(map(int,input("輸入:").split()))
    a.append(b)
for j in range(N):
    a[j].sort()
b=0
c=[]
for k in range(N):
    b+=(a[k][M-1])
    c.append(a[k][M-1])
c=list(dict.fromkeys(c))
print(b)
d=[]
e=True
for l in range(len(c)):
    if (b%c[l]) == 0:
        d.append(c[l])
        e=False
for m in range(len(d)):
    print(d[m],end=" ")

if e==True:
    print("-1")
