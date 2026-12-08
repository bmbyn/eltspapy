import random

# 1.1 Kordustega nimed. Antud on loend, kus nimed korduvad. Koosta programm, 
# mis väljastab nimed ilma kordusteta.
nimed = ["Mari", "Jüri", "Mari", "Kati", "Peeter", "Jüri", "Anna"] # nimede loend, mis sisaldab duplikaate
unikaalsed_nimed = [] # siia salvestame unikaalsed nimed

for nimi in nimed: #käi läbi iga nimi algses loendis
    if nimi not in unikaalsed_nimed: #kui seda nime uues nimekirjas veel ei ole, lisa see
        unikaalsed_nimed.append(nimi)

print("Nimed ilma kordusteta:", unikaalsed_nimed) #väljasta tulemus

#ülesanne 1.2 Vanused
# Koosta vanuste loend ja leia:
# suurim vanus,
# väikseim vanus,
# kogusumma,
# keskmine.

vanused = [15, 18, 14, 22, 17, 16]
suurim = max(vanused) #Otsime suurimat ja väikseimat arvu.
vaikseim = min(vanused)

summa = sum(vanused) #kõigi arvude summa ja keskmine
keskmine = summa / len(vanused)

print("suurim:", suurim)
print("vaikseim:", vaikseim)
print("summa:", summa)
print("keskmine:", keskmine)

# ülesanne 1.6 Jah/Ei vastus
# Koosta loend vastustega: „Jah, kindlasti!“, „Jah!“, „Võib-olla!“, „Ei!“. 
# Programm annab kasutaja küsimusele juhusliku vastuse.

vastused = ["Jah, kindlasti!", "Jah!", "Võib-olla!", "Ei!"]
k = input("Kirjuta küsimus: ") #küsime küsimuse
v = random.choice(vastused) # võtame juhusliku vastuse
print(v)

# ülesanne 2.13. Euroopa pealinnad
# Loo vähemalt 10 pealinnaga loend. Programm peab:
# kuvama iga linna eraldi,
# sorteerima linnad tähestiku järgi,
# lisama kaks kasutaja sisestatud pealinna,
# sorteerima uuesti,
# kuvama linnad veeruna koos järjekorranumbritega,
# kuvama kokkuvõtte: „Meie loendis on X Euroopa pealinna.“

linnad = ["Tallinn", "Riia", "Vilnius", "Helsingi", "Stockholm", "Oslo", "Berliin", "Pariis", "Rooma", "Madrid"]

for linn in linnad: #prindi iga linn eraldi
    print(linn)

linnad.sort() #sorteeri tähestikuliselt
print("sorteeritud:", linnad)

l1 = input("Lisa 1. pealinn: ") #kasutaja kahe linna lisamine
l2 = input("Lisa 2. pealinn: ")
linnad.append(l1)
linnad.append(l2)

linnad.sort() #sorteerime veel kord

nr = 1 #väljund koos numbritega, kasutades loendurit
for linn in linnad:
    print(str(nr) + ".", linn)
    nr = nr + 1

print("Meie loendis on " + str(len(linnad)) + " Euroopa pealinna.") # linnade koguarv

while True: # menüü jääb nähtavale, kuni vajutatakse 0
    print("1 - kuva loend")
    print("2 - lisa pealinn")
    print("3 - sorteeri")
    print("0 - valju")
    valik = input("Valik: ")

    if valik == "1":
        nr = 1
        for linn in linnad:
            print(str(nr) + ".", linn)
            nr = nr + 1
    elif valik == "2":
        uus = input("Uus pealinn: ")
        linnad.append(uus)
        print("Lisatud!")
    elif valik == "3":
        linnad.sort()
        print("Sorteeritud!")
    elif valik == "0":
        print("Head aega!")
        break
    else:
        print("Vale valik")