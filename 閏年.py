for i in range(1999,3001):
    if i%4!=0:
        print(i,"平年")
    elif i%100!=0:
        print(i,"閏年")
    elif i%400==0:
        print(i,"閏年")
    else:
        print(i,"平年")
