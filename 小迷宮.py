a=[[1,8,3,2,5],[5,2,9,12,17],[12,11,7,0,2],[13,1,2,4,6],[7,4,3,5,7]]
b=(input("輸入 : "))



print(a[0])
print(a[1])
print(a[2])
print(a[3])
print(a[4])





if int(b[1])-1==-1:
    前=100
else:
    前=a[int(b[0])][int(b[1])-1]

if int(b[1])+1==5:
    後=100
else:
    後=a[int(b[0])][int(b[1])+1]

if int(b[0])-1==-1:
    上=100
else:
    上=a[int(b[0])-1][int(b[1])]

if int(b[0])+1==5:
    下=100
else:
    下=a[int(b[0])+1][int(b[1])]







if int(b[1])-1==-1:
    print("前:無")
else:
    print("前:",前)

if int(b[1])+1==5:
    print("後:無")
else:
    print("後:",後)


if int(b[0])-1==-1:
    print("上:無")
else:
    print("上:",上)

if int(b[0])+1==5:
    print("下:無")
else:
    print("下:",下)








if 前!=100 and 前<後 and 前<上 and 前<下:
    print(前,"最小")
elif 後!=100 and 後<前 and 後<上 and 後<下:
    print(後,"最小")
elif 上!=100 and 上<前 and 上<後 and 上<下:
    print(上,"最小")
elif 下!=100 and 下<前 and 下<後 and 下<上:
    print(下,"最小")
























