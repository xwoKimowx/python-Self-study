import random 
import csv

def 抽紅包(幾張,幾人):
    小=[]
    for i in range(幾人-1):
        最多=幾張-幾人+1
        領到=random.randint(1,最多)
        幾張=幾張-領到
        小.append(領到)
        幾人=幾人-1
    小.append(幾張)
    return 小



while True:
    幾張=int(input("共有幾張? :"))
    幾人=int(input("共有幾人? :"))
    if 幾張<幾人 or 幾張==幾人:
        print("不夠分")
    else:
        break
全=[]
重複次數=int(input("重複次數? :"))

for i in range(重複次數):
    小=抽紅包(幾張,幾人)
    全.append(小)


with open('紅包.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    for k in range(重複次數):
        writer.writerow(全[k])