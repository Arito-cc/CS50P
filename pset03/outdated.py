'''
In a file called outdated.py, implement a program that prompts the user for a date, anno Domini, in month-day-year order, formatted like 9/8/1636 or September 8, 1636, wherein the month in the latter might be any of the values in the list below:

[
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
Then output that same date in YYYY-MM-DD format. If the user’s input is not a valid date in either format, prompt the user again. Assume that every month has no more than 31 days; no need to validate whether a month has 28, 29, 30, or 31 days.
'''



list = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

def check_day(day):
    if day <=31:
        return True
    return False

def check_month(month):
    if 0 < month and month <=12:
        return True
    return False

def date_int(day,month,year):
    return int(day),int(month),int(year)

def is_int(day,month,year):
    if day.isdigit() and month.isdigit() and year.isdigit():
        return True
    return False


while True:
    try:
        date = input("Date: ").strip()
        if ',' in date:

            month_dd,year = map(str.strip ,date.split(','))
            month,day = month_dd.split()
            month = month.capitalize()

            if month in list:
                month = (list.index(month))+1

                dd,mm,yyyy = date_int(day,month,year)

                if check_day(dd):
                    print(f"{yyyy}-{mm:02}-{dd:02}")
                    break


        elif '/' in date:
            month,day,year = date.split('/')
            if is_int(day,month,year):
                dd,mm,yyyy = date_int(day,month,year)

                if check_day(dd) and check_month(mm):
                    print(f"{yyyy}-{mm:02}-{dd:02}")
                    break

    except EOFError:
        break


