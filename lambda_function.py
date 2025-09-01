
# nested functions (functii in functii)
# definirea unei functii in interiorul altei functii
# utila cand vrei ca functia interna sa fie folosita doar in interiorul functiei principale (nu global in fisierul.py)

# calculator de TVA
# vrem o functie care calculeaza pretul final cu TVA
# in interiorul ei avem o functie care calculeaza doar TVA, iar asta nu ne intereseaza in afara functiei principale

def calculeaza_pret_final(pret, tva_procent):
    def calculeaza_tva(suma):                # nu poti apela functia calculeaza_tva direct in afara functiei calculeaza_pret_final
        return suma * tva_procent / 100

    tva = calculeaza_tva(pret)
    pret_final = pret + tva
    return pret_final

print(calculeaza_pret_final(325,21))

# daca vrem aceasta functie sa o folosim global, trebuie sa o declaram global, nu in alta functie
def calculeaza_tva(suma,tva_procent):
    return suma * tva_procent / 100
print(calculeaza_tva(100,19))

# functii lambda
# este o functie anonima, adica este fara nume
# sintaxa = lambda argumente : expresie
# 1. nu are nevoie de return - expresia e returnata automat
# 2. poate avea oricati parametri, dar doar o singur expresie

def aduna(x,y):
    return x + y

# functie lambda echivalenta
aduna_lambda = lambda x,y: x + y

print(aduna(3,4))
print(aduna_lambda(3,4))


# lambda intr-un exemplu list + map
numere = [1,2,3,4,5,6,7,8,9,10]
patrate = list(map(lambda x: x**2,numere))
print(patrate)
# map este o functie built-in si aplica functia lambda pentru fiecare element din al doilea argument


# exemplu simplu fara lambda
def patrat(x):
    return x ** 2
rezultat = list(map(patrat,numere))
print(rezultat)


# lambda + filter
# doar nr pare
# functia lambda de mai jos returneaza true doar pentru nr pare
# filter pastreaza doar elementele pt care functiea returneaza true
pare = list(filter(lambda x: x % 2 == 0,numere))
print(pare)

calcul = list(filter(lambda x: x * 5 < 35 and x * 3 > 22, numere))
print(calcul)


print(list(map(lambda x: x**2,[2,4,6])))   # lambda parametrii: expresie, argumente

print((lambda x,y,z: x * y * z)(4,12,7))
print(f"Acesta este un text {(lambda x,y,z: x * y * z)(4,12,7)}")

x = (lambda x,y,z: x * y * z)(4,12,7)
print(x)

# lambda + sorted
# sorted = functie built-in care returneaza o lista sortata a elementelor
# argumentul key = lambda x:x inseamna ca fiecare element x din lista va fi considerat tot x pentru sortare (exact asa cum e el)
numere_2 = [5,2,9,1,7]
sortare_desc = sorted(numere_2, key = lambda x: x, reverse=True)
print(sortare_desc)

sortare_desc = sorted(numere_2, key = lambda x: x % 7, reverse=True)
print(sortare_desc)

# lambda spune ca numerele pare primesc cheia 0, iar cele impare cheia 1, deci sorted pune parele inainte de impare
# daca e par, lambda returneaza 0
# sorted returneaza elementele astea dupa valorile returnate lambda
# 0 < 1, deci toate nr cu cheia 0 (pare) vin inainte, iar cele cu 1 (impare) vin dupa
sortare = sorted(numere_2,key = lambda x: 0 if x % 2 == 0 else 1)
print(sortare)

# sintaxa functie sorted => sorted(iterable, key = none, reverse = false)

studenti = [("Liviu", 8), ("Laura", 10), ("Cristi", 5)]
studenti_sortati = sorted(studenti, key=lambda student: student[1])
print(studenti_sortati)

for i in studenti_sortati:
    primul_element = i[0]
    print(primul_element)

studenti_sortati = sorted(studenti, key=lambda student: student[1], reverse=True)
print(studenti_sortati)

for i in studenti_sortati:
    primul_element = i[0]
    print(primul_element)