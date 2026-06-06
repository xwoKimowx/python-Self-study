import  sys
f = open('C:/python 作業/python(練習)/txt/test.txt', 'a')

yn="y"
while yn=="y":
    s=[]
    名字=input("輸入名字 : ")
    c=input("輸入國文 : ")
    e=input("輸入英文 : ")
    m=input("輸入數學 : ")
    s.append(名字)
    s.append(c)
    s.append(e)
    s.append(m)
    f.write(",".join(s))
    while True:
        yn=input("繼續寫入成績請打 y ，結束請打 n :")
        if yn=="y":
            f.write("\n")
            break   
        elif yn=="n":
                sys.exit()
        else:
            print("輸入有誤重新輸入:")
            continue 
        