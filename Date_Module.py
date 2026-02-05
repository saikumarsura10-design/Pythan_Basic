#Date Time Module
from datetime import date
DOB = date(1999,8,19)
print(DOB)

#Date Time current Time
from datetime import datetime as dt
my_date_time = dt(1999,8,19,12,30,)
print(my_date_time)
Time_now = dt.now()
print(Time_now)

#TIME DELTA
from datetime import datetime as dt
my_DOB = dt(1999,8,19)
Deffernce = my_DOB - dt.now()
print(Deffernce)

#timedelta recall function
from datetime import timedelta 
Today = date.today()
Past_days = Today - timedelta(days=50) # Not aplicable for months & years
print(Past_days)