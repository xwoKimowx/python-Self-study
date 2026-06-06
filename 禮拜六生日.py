import datetime
from dateutil.relativedelta import relativedelta
a=datetime.date(2023,1,30)
while (a.weekday())!=5:
        a=a+relativedelta(years=1)
print(a)

