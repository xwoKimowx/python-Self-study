while True:
    年=int(input("年，如(2000):"))
    月=int(input("月，如(01):"))
    日=int(input("日，如(01):"))
    import datetime
    今年 = datetime.date.today().year
    今月 = datetime.date.today().month
    今日 = datetime.date.today().day
    幾歲=今年-年
    幾月=今月-月
    幾日=今日-日
    if 幾月<0:
        幾歲-=1
        幾月+=12
    if 幾日<0:
        幾月-=1
        幾日+=30
        if 幾月<0:
            幾歲-=1
            幾月+=12
    print(幾歲,"年",幾月,"月",幾日,"日")
