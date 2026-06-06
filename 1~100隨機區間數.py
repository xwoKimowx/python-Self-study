a=(int(input("輸入要產生幾個數 : ")))
b=[]
c=[]
import random
for i in range(a):
    b.append(random.randint(1, 100))
print(b)
for p in range(0,100,10):
    d=[]
    for j in range(a):
        if b[j]>p and b[j]<(p+9):
            d.append(b[j])
    c.append(d)
for u in range(0,90,10):
    print(u,"~",(u+9),c[u//10])
print("90 ~ 100",c[9])