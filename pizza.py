import datetime
while True:
    try:
        size=int(input("Izvelies izmeru: 1(20cm), 2(30cm), 3(40cm)"))
        extra_cheese=int(input("Vēlies extra sieru? 1(jā), 2(nē)"))
        extra_mushrooms=int(input("Vēlies extra senes? 1(jā), 2(nē)"))
        extra_sauce=int(input("Vēlies extra merce? 1(jā), 2(nē)"))
        if (size==1 or size==2 or size ==3) and (extra_cheese==1 or extra_cheese==2) and (extra_mushrooms==1 or extra_mushrooms==2) and (extra_sauce==1 or extra_sauce==2):
            break

    except:
        print("Ievadi skaitli!")
        print("Ievadi 1 vai 2 vai 3!")

def extra():
    global price1
    price1=0
    if extra_cheese == 1:
        price1+=2
    elif extra_cheese == 2:
        price1+=0
    if extra_mushrooms == 1:
        price1+=3
    elif extra_mushrooms == 2:
        price1+=0
    if extra_sauce == 1:
        price1+=1
    elif extra_sauce == 2:
        price1+=0
        

def calc():
    global price2
    price2=0
    global total_price
    if size== 1:
        price2+=10
        extra()
        total_price=price1+price2
    elif size == 2:
        price2+=15
        extra()
        total_price=price1+price2
    elif size == 3:
        price2+=20
        extra() 
        total_price=price1+price2
    return total_price

cena=calc()
print("Pica maksā:",cena,"eiro")
