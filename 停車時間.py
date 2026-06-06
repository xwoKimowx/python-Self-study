a="2018/3/1 08:20"
b="2018/3/3 05:30"
a1=(int(a[7]))
a2=(int(a[9:11]))
a3=(int(a[12:14]))
b1=(int(b[7]))
b2=(int(b[9:11]))
b3=(int(b[12:14]))
c=b1-a1
if b3>a3:
    e=b3-a3
else:
    b2-=1
    b3+=60
    e=b3-a3

if b2>a2:
    d=b2-a2
else:
    c-=1
    b2+=12
    d=b2-a2

print(c,"天",d,"小時",e,"分鐘")
