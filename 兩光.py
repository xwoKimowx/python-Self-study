
z=[int(i) for i in input("輸入:").split(' ')]
print(z)
x=(z[0]*2+z[1]*3)%4
if x==0:                           
    print('凶')
if x==1:
    print('大凶')
if x==2:
    print('吉')
if x==3:
    print('大吉')