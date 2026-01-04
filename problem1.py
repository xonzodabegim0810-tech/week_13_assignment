#The Exam Countdown Timer
import datetime as dt
year = int(input("Enter the exam year: "))
month = int(input("Enter the exam month: "))
day = int(input("Enter the exam day: "))

exam_date = dt.date(year, month, day)
now = dt.date.today()
difference = exam_date - now


if exam_date > now: 
    print(f"You have {difference.days} days left to study!")
elif exam_date == now:
    print(f"Good luck! The exam is today.")
elif exam_date < now:
    print(f"The exam was {abs(difference.days)} days ago.")