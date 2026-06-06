import json

def 填空(題目,答案):
    print(題目)
    對=錯=0
    while True:
        作答=input("請作答:")
        if 作答==答案:
            print("恭喜答對")
            對+=1
            break
        else:
            print("答案錯誤，在試一次")
            錯=1
            對=-1
            continue
    return 對,錯



def 選擇(題目,答案,選項):
    import random
    print(題目)
    ABCD={}
    對=錯=0
     
    for i in range(len(選項)):
        暫=random.choice(選項)
        ABCD[chr(ord("A")+i)]=暫
        選項.remove(暫)

    for key in ABCD:
        print(key+"."+ABCD[key])
    while True:
        作答=input("請作答:")
        作答=作答.upper()
        if (ABCD[作答])==答案:
            print("恭喜答對")
            對+=1
            break
        else:
            print("答案錯誤，在試一次")
            錯=1
            對=-1
            continue
    return 對,錯


def 綜測(答案,選項):
    import random
    ABCD={}
    對=錯=0
     
    for i in range(len(選項)):
        暫=random.choice(選項)
        ABCD[chr(ord("A")+i)]=暫
        選項.remove(暫)

    for key in ABCD:
        print(key+"."+ABCD[key])
    while True:
        作答=input("請作答:")
        作答=作答.upper()
        if (ABCD[作答])==答案:
            print("恭喜答對")
            對+=1
            break
        else:
            print("答案錯誤，在試一次")
            錯=1
            對=-1
            continue
    return 對,錯

def 句子(題目,答案):
    print(題目)
    對=錯=0
    while True:
        作答=input("請作答:")
        無空格作答=作答.replace(" ", "")
        if 無空格作答==答案:
            print("恭喜答對")
            對+=1
            break
        else:
            print("答案錯誤，在試一次")
            錯=1
            對=-1
            continue
    return 對,錯


v = 'data.json'

with open(v, 'rb') as f:
    data = json.loads(f.read().decode('utf-8'))

b對=b錯=0

for item in data:
    if item=="題組一":
        for i in range(len(data["題組一"])):
            if (data["題組一"][i]["題型"])=="填空":
                a對,a錯=填空(data["題組一"][i]["題目"],data["題組一"][i]["答案"])
            if (data["題組一"][i]["題型"])=="選擇":
                a對,a錯=選擇(data["題組二"][i]["題目"],data["題組二"][i]["答案"],data["題組二"][i]["選項"])
            b對+=a對
            b錯+=a錯
        print("對",b對,"題，錯",b錯,"題")


    if item=="題組二":
        for i in range(len(data["題組二"])):
            a對,a錯=選擇(data["題組二"][i]["題目"],data["題組二"][i]["答案"],data["題組二"][i]["選項"])
            b對+=a對
            b錯+=a錯
        print("對",b對,"題，錯",b錯,"題")
    

    if item=="題組三":
        for i in range(len(data["題組三"])):
            a對,a錯=選擇(data["題組三"][i]["題目"],data["題組三"][i]["答案"],data["題組三"][i]["選項"])
            b對+=a對
            b錯+=a錯
        print("對",b對,"題，錯",b錯,"題")  


    if item=="題組四":
        print(data["題組四"][0]["文章"])
        for i in range(len(data["題組四"])):
            a對,a錯=綜測(data["題組四"][i]["答案"],data["題組四"][i]["選項"])
            b對+=a對
            b錯+=a錯
        print("對",b對,"題，錯",b錯,"題")  


    if item=="題組五":
        print(data["題組五"][0]["文章"])
        for i in range(len(data["題組四"])):
            a對,a錯=選擇(data["題組五"][i]["題目"],data["題組五"][i]["答案"],data["題組五"][i]["選項"])
            b對+=a對
            b錯+=a錯
        print("對",b對,"題，錯",b錯,"題")  


    if item=="題組六":
        for i in range(len(data["題組六"])):
            if (data["題組六"][i]["題型"])=="單字":            
                a對,a錯=填空(data["題組六"][i]["題目"],data["題組六"][i]["答案"])
            if (data["題組六"][i]["題型"])=="整句":  
                a對,a錯=句子(data["題組六"][i]["題目"],data["題組六"][i]["答案"])
            b對+=a對
            b錯+=a錯
        print("對",b對,"題，錯",b錯,"題")