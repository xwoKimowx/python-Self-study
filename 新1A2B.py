def 隨機數(範圍,隨機數長度,是否可以重複):
    import random
    if 是否可以重複==False:
        答案=random.sample(範圍,隨機數長度)
    elif 是否可以重複==True:
        答案=[]
        for i in range(隨機數長度):
             
            a=(random.randint(0,10-i))
            答案.append(範圍[a])
    return 答案


def 猜測結果(猜測數,答案):
    A=B=0
    for i in range(3):
            if int(猜測數[i]) == 答案[i]:
                A+=1
            elif int(猜測數[i]) in 答案:
                B+=1
    return A,B


def 是否再玩一次():
    while True:
        yorn = input("在玩一次請按 y，結束遊戲請輸入 n: ")
        if yorn.lower() == 'y':
            return True
        elif yorn.lower() == 'n':
            print("遊戲結束!")
            sys.exit()
        else:
            print("輸入錯誤，請再輸入一次")

    
def 猜測數(是否可以重複, 隨機數長度):
    while True: 
        if 是否可以重複==False:
            猜測數 = input("你要猜多少(3個字，數字不可重複):")
            
        elif 是否可以重複==True:
            猜測數 = input("你要猜多少(3個字，數字可重複):")

        if not 猜測數.isdigit():
            print("***請輸入有效的數字***")
            continue
        if len(猜測數)!=隨機數長度:
        
            print("***你猜的數字長度不對***")
            continue
        if 是否可以重複==False:
            if len(set(猜測數)) != 隨機數長度:
                print("***猜測數字有重複***")
                continue
        return 猜測數

import os, sys

while True:
    範圍=(list(range(0,9+1)))
    隨機數長度=3
    是否可以重複=False
    次數=0
    A=B=0
    a=隨機數(範圍,隨機數長度,是否可以重複)
    print(a)
    while A!=3:
        A=B=0


        次數+=1
        猜 = 猜測數(是否可以重複, 隨機數長度)
        b=猜測結果(猜,a)
        A=b[0]
        B=b[1]

        print(A,"A",B,"B")
    print("答對了，你猜了",次數,"次")

    print("#"*80)
    if not 是否再玩一次():
        break





        




