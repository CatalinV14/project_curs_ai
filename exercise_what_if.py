from tema import favourite_movies   # am importat favourite_movies din fisierul tema

# from folder_date.data_2 import favourite_movies_2    -> from director.fisier.py import list/dict/funct

# from data import *                                   -> from fisier.py import * = importi tot ce contine fisier.py


# cum importam dintr-un fisier.py care se afla intr-un alt proiect sau oriunde in pc-ul nostru
# sys.path este o lista in Python care contine toate path-urile in care interpretorul Python cauta module cand faci import
 # import sys
 # sys.path.append('C:/Users/User/Desktop/data_science')
 # from chipotle_exercitii_1 import dict_lst_etc


# afisarea filmelor folosind o bucla "for"
print("mai jos avem afisarea filmelor folosind o bucla for:\n")    # \n ne pune o linie goala in afisarea printului nostru
for movie in favourite_movies:
    print(movie["title"])           # toate printurile din "tema" ruleaza si in fisierul "exercise_what-if"

# afisarea filmelor folosind o bucla "while"
print("mai jos avem afisarea filmelor folosind o bucla while:")
x = 0      # initializam indexul
while x < len(favourite_movies):
    print(favourite_movies[x]["title"])    # accesam titlul pe baza indexului
    x += 1  # incrementam indexul

# calcularea unei medii a valorii de rating pt fiecare film
total_rate = 0
i = 0             # o vom folosi ca index pt a parcurge lista de filme in bucla while
while i < len(favourite_movies):                   # cautam in favourite_movies
    total_rate += favourite_movies[i]["rating"]    # populam total_rate cu ce avem la rating in favourite_movies si calculam total_rate ca suma a rating-urilor
    i += 1

average_rate = total_rate / len(favourite_movies)  # calculam media rating-urilor
print(f"Average rating: {average_rate}")

# identificarea celui mai nou film
newest_movie = favourite_movies[0]      # presupunem ca primul film este cel mai nou
for movie in favourite_movies[1:]:          # incepem de la al doilea film (index 1) -> de numeste SLICE (practic nu se mai face prima verificare degeaba, adica primul film cu el insusi
    if movie["year"] > newest_movie["year"]:
        newest_movie = movie            # actualizam variabila
print(f"newest movie: {newest_movie['title']} - {newest_movie['year']}")

fructe_lst = ["mar","banana","portocala","kiwi"]

# slicing la liste: sintaxa ar fi: lista[start : stop : step]
print(fructe_lst[1:3])  # de la index 1 la index 3
print(fructe_lst[:3])   # de la inceput pana la indexul(n-1), adica index(2) in cazul nostru
print(fructe_lst[2:])   # de la index(n) pana la final
print(fructe_lst[::2])  # ia fiecare al doilea element (din 2 in 2)

numere = [0,1,2,3,4,5,6,7,8,9]
sublista = numere[1:8:2]   # elementele de la 1 la 8-1, sarind cate 2 elemente
print(sublista)


# listarea actorilor fiecarui film
stars_by_movies = ""       # initializam un string gol (aici vom aduna toate titlurile si actorii)
for movie in favourite_movies:
    stars_by_movies += movie["title"] + ":"

    for star in movie["actors"]:
        stars_by_movies += star + ", "

    stars_by_movies = stars_by_movies.strip(", ")  # elimina toate virgulele si spatiile care apar la inceput sau la sfarsit / strip() e o metoda folosita pentru stringuri
    stars_by_movies += "\n"

print(stars_by_movies)


# functie care face exact aceeasi chestie ca mai sus

def lista_stars_by_movies(movies):

    stars_by_movies = ""
    for movie in movies:
        stars_by_movies += movie["title"] + ": "

        for star in movie["actors"]:
            stars_by_movies += star + ", "

        stars_by_movies = stars_by_movies.strip(", ")
        stars_by_movies += "\n"

    return stars_by_movies

print(lista_stars_by_movies(favourite_movies))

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