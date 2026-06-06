a = []
d = int(input("幾個線段:"))
for k in range(d):
    e = list(map(int, input("起始與結束:").split()))
    a.append(e)

b = []
for i in range(len(a)):
    for j in range((a[i][-1]) - (a[i][0]) + 1):
        b.append((a[i][0]) + j)
b = list(set(b))
c = []
f = b[0]
g=[]
for k in range(len(b)):
    if (k+1) != (len(b)):
        if ((b[k])+1) != (b[(k+1)]):
            c.append(f)
            c.append(b[k])
            f = (b[(k+1)])
            g.append(c)
            c=[]
    elif (k+1) == (len(b)):
        c.append(f)
        c.append(b[k]) 
        g.append(c)    
h = 0
for l in range(len(g)):
    h += ((g[l][1])-(g[l][0]))
print(h)