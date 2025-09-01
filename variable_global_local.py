# variabila globala = o variabila definita in afara oricarei functii/clase
# poate fi citita din orice functie

mesaj = "Hello!"  # variabila globala

def afisare():
    print(mesaj)

afisare()

# variabila locala = variabila creata in interiorul unei functii si exista cat timp se executa functia
# nu poate fi accesata inafara functiei

def salut():
    text = "Welcome!"  # variabila locala
    print(text)

salut()
# print(text) - va da eroare

# modificarea unei var globale intr-o functie
# modifici cu "global" + nume_variabila

# in situatia de mai jos, python vede ca face atribuire +=, deci considera variabila locala -> eroare
#counter = 0
#def increment():
    #counter += 1

#increment()


# folosirea "global"
# "global counter" -> Python modifica variabila globala

counter = 0
def increment():
    global counter
    counter +=1     # era 0 initial, a devenit 1
increment()
print(counter)

# variabilele globale mutabile si imutabile
# mutabile (list,dict) -> le poti modifica fara "global"

lista = [1,2,3]

def adauga_element():
    lista.append(4)  # merge fara global
adauga_element()
print(lista)

# evita modificarea directa a variabilelor globale din functii
# e mai bine sa returnezi o valoare si sa o reasignezi in global:
counter = 0
def increment_2(val):
    return val + 1
counter = increment_2(counter)
print(counter)