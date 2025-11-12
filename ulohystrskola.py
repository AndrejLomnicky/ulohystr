#spojenie reťazcov s+s1,p=s*8->namnoženie reťazcov,
#vytvorte retazec ktory ma od 8 do 16 znakov tak aby sa v nom striedala samohlaska a spoluhlaska
import random
samoh="aeiouy"
spol="qwrtzpsdfghjklxcvbnm"
dlzka=random.randrange(start=8,stop=17)
vysledok=""
for i in range(dlzka):
    if i%2==0:
        temp=random.randrange(0,len(spol))
        vysledok=vysledok+spol[temp]
    else:
        temp=random.randrange(0,len(samoh))
        vysledok=vysledok+samoh[temp]
print(vysledok)

