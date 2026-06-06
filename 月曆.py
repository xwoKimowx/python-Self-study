a=[31,28,31,30,31,30,31,31,30,31,30,31]
b=int(input("輸入月份:"))
c=2
for i in range(int(b)-1):
    c+=a[i]
d=c%7
#print(d)
print(" 日  一  二  三  四  五  六")
print("    "*d,end="")
e=d
for j in range(1,a[int(b)-1]+1):
    print('{0:>2}'.format (j),end="  ")
    e+=1
    if e>=7:
       e=0
       print("")