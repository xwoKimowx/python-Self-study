import calendar
import datetime
a=(input("輸入年月用 空白 分格 : "))
year,month=map(int,a.split()) 
c=datetime.date(year,month,1)
print(" 日  一  二  三  四  五  六")

if (c.weekday())==6:
    print(end=" ")
else:
    print("    "*(c.isoweekday()),end=" ")

for j in range(calendar.monthrange(year, month)[1]):
    
    print('{:2}'.format(c.day), end="  ")
   
    if (c.weekday())==5:
       print(" ")
       print(end=" ")
       c=c+datetime.timedelta(days=1)
    else:
        c=c+datetime.timedelta(days=1)


#(c.isoweekday())
#(c.weekday())