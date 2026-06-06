a=(input("輸入行列用 空白 分格 : "))
print(a)
print("*"*50)
b=a.split() 
c=[]
import random
import sys

for k in range(int(b[1])):
    c.append([])

for j in range(int(b[0])):
    for i in range(int(b[1])):
        c[i].append(random.randint(1, 20))

for n in range(int(b[0])):
    for m in range(int(b[1])):
        print('{0:>2}'.format(c[m][n]),end="  ")
    print("")


e=c[0][0]
for g in range(int(b[0])):
    for h in range(int(b[1])):
        if c[h][g]>e:
            e=c[h][g]
print("*"*50)
print("最大的數是:",e)


for y in range(int(b[0])):
    for t in range(int(b[1])):
        if c[t][y]==e:
            print(y,t)
            sys.exit()







