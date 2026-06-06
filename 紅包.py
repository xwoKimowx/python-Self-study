import random , sys
while True:
    幾張=int(input("共有幾張? :"))
    幾人=int(input("共有幾人? :"))
    if 幾張<幾人 or 幾張==幾人:
        print("不夠分")
    else:
        break

for i in range(幾人-1):
    while True:
        下一個=input("抽按 0 ，結束按 1 :")
        if 下一個=="0":
            break
        elif 下一個=="1":
            sys.exit()
        else:
            print("輸入有誤重新輸入:")
            continue 
    最多=幾張-幾人+1
    領到=random.randint(1,最多)
    幾張=幾張-領到
    print("你領到",領到)
    幾人=幾人-1
print("")
print("最後剩",幾張,"張拿走")