def frienta(num, c) :
    a = 0
    b = c[num]
    while b != num :
        a += 1
        b = c[b]                
    return a+1


c = [4,7,2,9,6,0,8,1,5,3]
d = [5,2,1,2,5,5,5,2,5,2]

""" while True:
    e = int(input("請輸入 0~"+str(len(c)-1)+" 的數字: "))
    print("朋友數 => ", frienta(e,c))
    print("標準答案 => ", d[e]) """

print("答案:", d)
for i in range(len(c)) :
    print("編號 ", i, " 的朋友數為 => ", frienta(i,c))