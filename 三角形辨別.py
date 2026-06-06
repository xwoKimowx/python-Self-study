邊=list(map(int,input("輸入三個邊長:").split()))
邊.sort()
a,b,c=邊[0],邊[1],邊[2]
print(a,b,c)
if a+b<=c:
    print("不能形成三角形")
elif a*a+b*b<c*c:
    print("鈍角三角形")
elif a*a+b*b==c*c:
    print("直角三角形")
elif a*a+b*b>c*c:
    print("銳角三角形")