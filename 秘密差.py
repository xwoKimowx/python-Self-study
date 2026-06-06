a=(input("輸入 : "))
b=0
c=0
for i in range(0,len(a)):
    if i % 2 == 0:
        c += (int(a[i]))
    else:
        b += (int(a[i]))
print(b,c)
print(abs(b-c))



'''
for i in range(0,len(a),2):
#    print(int(a[i]))
    b+=(int(a[i]))
for v in range(1,len(a),2):
#    print("index:",v, end="")
#    print("字串內容:",int(a[v]))
#    print(int(a[v]))
    c+=(int(a[v]))
    '''

