from datetime import date
#def input_hello():
    #print("Hello world")

#def kvadrats(x):
    #return x*x
#input_hello()
#print("Rezultāts: ", kvadrats(5))
while True:
    try:
        year=int(input("Ievadi gadu(1970-2026):"))
        if year >=1970 and year <=2026:
            break
    except:
        print("ievadi skaitli")
        print("ievadi no 1970 lidz 2026")

while True:
    try:
        month=int(input("Ievadi menesi(1-12):"))
        if month >=1 and month <=12:
            break
    except:
        print("ievadi skaitli")
        print("ievadi no 1 lidz 12")

while True:
    try:
        day=int(input("Ievadi dienu(1-31):"))
        if day >=1 and day <=31:
            break
    except:
        print("ievadi skaitli")
        print("ievadi no 1 lidz 31")

if month <= 12 and day <=31 and year <=2026:
    today=date(year,month,day)
    christmas=date(today.year,12,25)
    days_left=christmas-today
    print("Palika lidz Xmas" ,year, "gada" ,days_left.days,"dienas")
else:
    print("Šis datums vēl neeksiste")

