from xml.dom.minidom import ProcessingInstruction

basket_emoticoane = ["🍎", "🍌", "🍇", "🍉", "🍎", "🍌", "🍌"]
basket = ["apple","banana","watermelon","cheery"]
print(type(basket[0]))

# asocierea basketului cu preturile

preturi = [12.5,7.8,4.25, 10.0]

basket_preturi = {}                          # initializam un dict gol in care vom pune fructele + preturile
for i in range(len(preturi)):                # parcurgem de la 0 la lungimea listei de preturi - 1
    basket_preturi[basket[i]] = preturi[i]   # pentru fiecare index i, iei fructul de la pozitia i din lista basket
                                             # si ii asociem pretul de la pozitia i din lista de preturi
    print(basket_preturi)

for i in range(8): # range de 8 ne afiseaza de la 0 la 7 (calculeaza de la 0 la n-1)
    print(i)


# zip leaga el 0 din basket cu el 0 din preturi, apoi el 1 din basket cu el 1 din preturi etc...
# dict() transformaperechile acelea intr-un dictionar
basket_preturi2 = dict(zip(basket,preturi))
print(basket_preturi2)

print(preturi)  # este ca tip de date o lista definita mai sus
for i in preturi: # iteram prin toate elementele listei si le afiseaza pe rand
    print(i)

for fruct in basket: # parcurgem lista nasket
    if "a" in fruct: # verificam daca o conditie este respectata: daca a se regaseste in elementele din basket
        print(fruct)

# bucla for e folosita pentru a itera printr-o secventa (lista, tuple, string, dict, range, set) si executa un bloc de cod pentru fiecare element

# un set pe care l-am parcurs cu un for.
fructe = {"mar","banana","portocala"}
for i in fructe:
    print(i)

# un string pe care l-am parcurs cu un for
text = "Python"
for litera in text:
    print(litera)

# o lista de tuples pe care o parcurgem cu un for
perechi = [(1,"a"),(2,"b"),(3,"c")]   # o lista cu 3 elemente
for i,j in perechi:
    print(i,j)


#un dictionar (are chei si valori) pe care il parcurgem cu for
individ = {
    "nume":"Catalin",
    "varsta":31
}

print(individ)
print(individ.items())          # metoda .items returneaza un obiect iterabil ce contine perechi (cheie,valoare)

for cheie,valoare in individ.items():
    print(cheie,valoare)

# o lista simpla pe care o parcurgem cu  un for
for i in [0,1,2.56,"Python",4,(256,"Cata")]:
    print(i)

# Bucla while
# while executa codul cat timp o conditie este adevarata
# while conditie: continutul buclei
# conditia = expresie booleana care controleaza bucla (Daca este True, codul continua)

x = 0
while x < 5:   # incepem cu o bucla while si conditia este x<5
    print(x)
    x += 1     # x = x + 1
               # se face bucla de la 0 la 4

x = 0
while x < 5:
    x += 1
    print(x)  # se face bucla de la 1 la 5

animals = [
    {"name":"Luna","type":"dog","age":7},
    {"name":"Ari","type":"mouse","age":12},
    {"name":"Bobby","type":"cat","age":7}
]

for animal in animals:
    if animal["type"] == "dog":
        print("este un caine")
    elif animal["type"] == "cat":
        print(animal["name"],"este pisica.")
    else:
        print("nu e nici caine nici pisica")


# structura de if in if
for animal in animals:
    if animal["type"] == "dog":
        print(f"{animal['name']} este un caine")
        if animal["age"] > 10:
            print(f"{animal['name']} este un caine batran")
        else:
            print(f"{animal['name']} este un caine tanar")
    elif animal["type"] == "cat":
        print(f"{animal['name']} este pisica.")
    else:
        print(f"{animal['name']} nu e nici caine, nici pisica, ci este {animal['type']}.")


# while nu se foloseste cu range
# range creeaza o secventa de numere, iar for stie sa ia fiecare element din acea secventa automat
# while range(5) -> intra in bucla infinita
# este recomandat ca range sa se foloseasca impreuna cu for
i = 0
while i in range(5):
    print(i)
    i+=1


x = 0
animals_2 = ["dog","cat","bird","dog","dog","hamster"]
while x < (len(animals_2)):        # while x<5
    animal = animals_2[x]          # am creat o variabila noua (animal), iar elem din lista aflat la pozitia x il punem in variabila
    if animal == "dog":
        print(f"Animalul {x} este un caine.")
    elif animal =="cat":
        print(f"Animalul {x} este o pisica.")
    else:
        print(f'Animalul {x} nu este nici caine, nici pisica')
    x +=1                          # daca nu faceam incrementarea cu 1 se intra intr-o bucla infinita

print(x)

# verificare de nr pare
# bucla while ce contine in care la randul sau contine if
x = 0
while x <= 100:
    if x % 2 == 0:
        print(f"{x} este par")
        if x > 50:
            print(f"{x} este par si mai mare decat 50")
    else:
        print(f"{x} este impar")
    x += 1