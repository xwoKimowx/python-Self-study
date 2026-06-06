import random
while True:
    
    
    隨機數 = random.sample(range(10),3)
    #print(隨機數)
    次數=0
    A=B=0
    while A!=3:
        A=B=0
        
        猜測數 = input("你要猜多少(三位數): ")
        if len(猜測數)!=3:
        
            print("***你猜的數字長度不對***")
            continue
        次數+=1
        for i in range(3):
            if int(猜測數[i]) == 隨機數[i]:
                A+=1
            elif int(猜測數[i]) in 隨機數:
                B+=1
        print(A,"A",B,"B")
    print("答對了，你猜了",次數,"次")
   
    print("#"*80)
    y = input("在玩一次請輸入 0 : ")
    if y!=("0"):
        break
print("遊戲結束!")
