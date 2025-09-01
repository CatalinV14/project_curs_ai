
# decorator = o metoda de a impacheta (wrapped) o functie pentru a-i adauga functionalitate fara sa ii modificam codul direct
# sintaxa: def "nume_decorator":
# ...
# @nume_decorator
# def nume_functie:
# ...
# nume_functie()

# am creat decoratorul
def decoratorul_meu(functie_originala):   # decoratorul primeste o functie ca argument
    def functie_noua():                   # definim o fct interna care face wrapped pe fct originala
        print("inainte de functie")       # cod care ruleaza inainte de functia originla
        functie_originala()               # apelam functia originala
        print("dupa functie")             # codul care ruleaza dupa functia originala
    return functie_noua                   # returnam functia interna, fara paranteze, pentru a fi apelata

# aici utilizez decoratorul creat mai sus
@decoratorul_meu
def salut():
    print("salutare tuturor")

# am apelat functia salut
# s-a executat tot ce are functia salut in interiorul ei + functionalitatea data de decorator
salut()

def decorator(filling_function):
    def taco():
        print("🌮 Pun sos înainte...")
        filling_function()
        print("🌮 Mai pun și salată după.")
    return taco

@decorator
def adauga_carne():
    print("🥩 Carne gătită.")

adauga_carne()


# un exemplu de decorator care dubleaza rezultatul unei functii care returneaza un numar
def dubleaza_rezultatul(functie):
    def functie_noua():
        rezultat = functie()
        return rezultat *2
    return functie_noua
@dubleaza_rezultatul
def numar():
    return 5

print(numar())

@dubleaza_rezultatul
def functie_string():
    return "Hello"

print(functie_string())

# cand Python intalneste @decorator, decoratorul este apelat imediat, dar inca nu ruleaza functia originala
# decoratorul primeste functia ca argument si returneaza o functie noua (wrapped)
# cand apelezi functia decorata, functia nou creata de decorator, se executa

# de ce este util decoratorul?
# separa responsabilitatile si se ocupa de lucruri aditionale
# un singur decorator poate fi folosit pentru mai multe functii
# curatenie in cod - nu bagi peste tot aceleasi bucati repetitive
# poti activa/dezctiva anumite comportamente doar punand sau scotand @nume_decorator



# *args - permite functiei sa primeasca orice numar de argumente pozitionale
# se scrie cu * inainte
# ininteriorul functiei, args devine un tuple cu toate argumentele primite

# suma pt 2 nr
def sum2(a,b):
    return  a + b
print(sum2(10,20))

# suma pt 3 nr
def sum3(a,b,c):
    return  a + b + c
print(sum3(10,20,30))

# suma pt 4 nr
def sum4(a,b,c,d):
    return  a + b + c + d
print(sum4(10,20,30,40))


# args este un argumet pe care il primeste functia
# *args este un tuple ce contine toate argumentele pozitionale primite de functie
def suma(*args):
    return  sum(args)

print(suma(10, 20))
print(suma(10, 20, 30, 40, 50,60,70, 400))

# **kwargs permite functiei sa primeasc orice nr de argumente denumite
# se scrie cu ** inainte de nume
# in interiorul functiei, kwargs devinde un dictionar cu perechi: cheie:valoare

def prezentare(**kwargs):
    for cheie,valoare in kwargs.items():
        print(f"{cheie}:{valoare}")

# dict.items() returneaza toate perechile cheie:valoare ale unui dictionar
# folosita pt a itera printr-un dictionar


# apelam functia cu diferite argumente numite
prezentare(nume = "Mircea", varsta = 31)
prezentare(marca = "Tesla", model = "model 3", anul = 2023)

# **kwargs -> permite functiei sa primeasca un nr variabil de argumente numite(cheie:valoare)


# Decorator ce foloseste *arg pentru a putea prelua orice nr de argumente de la functia dorita:
def decorator_3(functia_originala):
    def functie_noua(*args):
        print("inainte de functie")
        rezultat = functia_originala(*args) # aici se calculeaza noua variabila rezultat si ea e 8 (nu se afiseaza aici)
        print(rezultat)                     # daca pun acest print se va afisa aici valoarea variabila rezultat
        print("dupa functie")
        return rezultat

    return functie_noua

@decorator_3
def aduna(a,b):
    return  a + b
print(aduna(5,3))

# generator = o functie speciala care produce valori pe rand pe masura ce ele sunt cerute, in loc sa genereze toate valorile deodata si sa le stocheze in memorie
# o functie normala in python -> folosim return
# un generator -> folosim yield (in loc de return)

# un generator foloseste memoria mai eficient decat o functie normala

# definirea unui generator folosind yield in loc de return
def numere_pare(n):
    for i in range(n):
        if i % 2 == 0:
            yield i

for numar in numere_pare(10):
    print(numar)

# yield tine minte unde a ramas functia, astfel incat la urmatoarea iteratie sa continue unde a ramas
# nu ocupa multa memorie pentru ca nu genereaza toate valorile deodata

# cand se folosesc generatori?
# datele sunt foarte mari: fisiere mari, milioane de valori
# economisesti memorie


# acelasi exemplu dar cu return
def numere_pare2(n):
    lista = []
    for i in range(n):
        if i % 2 == 0:
            lista.append(i)
    return lista

rezultat_nou = numere_pare2(10000)
print(rezultat_nou)
# toate valorile sunt stocate in memorie in lista


# yield emite cate un element pe rand si fara sa stocheze cele 100000 elemente in memorie
# filtrarea if i <5 face ca doar 5 elemente sa fie produse
def elemente_mici(n):
    for i in range(n):
        if i <5:
            yield i

for e in elemente_mici(100000):
    print(e)


gen = elemente_mici(100)
# next() il folosim pentru a lua elementele unul cate unul
print(next(gen))
print(next(gen))
print(next(gen))

# daca apelam next() dupa ce generatorul s-a terminat, apare StopIteration