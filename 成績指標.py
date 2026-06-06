人數正確=True
while 人數正確:
    人數=int(input("輸入有幾人:"))
    if 人數>=1 and 人數<=20:
        人數正確=False
    else:
        print("輸入錯誤，請輸入1~20之間的數。")

分數=list(map(int,input("輸入分數:").split()))
分數.sort()
for i in range(人數):
    print(分數[i],end=" ")
print( )

if 分數[0] >= 60:
     print("沒有不幸")
     print(分數[0])
elif 分數[-1] < 60:
     print(分數[-1])
     print("沒有幸運")
else:
    for j in range(人數):
        if 分數[j] >= 60:
            print(分數[j-1])
            print(分數[j])
            break