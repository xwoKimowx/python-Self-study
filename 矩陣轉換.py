行,列,個指令 = map(int,input("輸入行 列 指令:").split())
a=[]
for i in range(行):
    b=list(map(int,input("輸入:").split()))
    a.append(b)
指令=list(map(int,input("輸入指令:").split()))
for j in range(個指令):
    if 指令[j] == 0:
        d=[]
        for k in range(len(a[0])):
            c=[] 
            for l in range(len(a)):
                c.insert(0,(a[l][k]))
            d.append(c)
        a=d
    if 指令[j] == 1:
        for m in range((len(a[0]))//2):
            a[m],a[-(m+1)] = a[-(m+1)],a[m]
print(a)

