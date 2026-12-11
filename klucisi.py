import random
pcwin=0
playerwin=0
pcpoints=[]
playerpoints=[]
for i in range(5):
    metiens=int(input("Ievadi skaitli, lai met klucīšu:"))
    player=random.randint(1,6)
    playerpoints.append(player)
    print("Player klucīšu metienu summa:",player)
    pc=random.randint(1,6)
    pcpoints.append(pc)
    print("Datora Klucīšu metiens:",pc)
    if pc>player:
        print("Dators uzvar.")
        pcwin+=1
    elif pc<player:
        print("Player uzvar.")
        playerwin+=1
    else:
        print("Draw.")


print("Player points from 1 to 5 round",playerpoints)
print("Datora points from 1 to 5 round",pcpoints)
if pcwin>playerwin:
    print("Uzvareja dators")
else:
    print("Uzvareja player")
    

