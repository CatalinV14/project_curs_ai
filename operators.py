

# operatori artimetici de baza, deja cunoscuti:
# + adunare
# - scadere
# * inmultire
# / Impartire
# % Modulo (restul impartirii)


# exemple cu modulo
print(15 % 3)
x = 15
y = 3
print(x % y)
print(15 % 2)

# exemple cu ridicarea la putere
print(2 ** 3) # 2 la puterea a3a
print(3 ** 5)

# impartirea intreaga (floor division)
print(7 // 2) # 7/2 = 3.5 -> rezultatul impartirii intregi este 3

# operatori de atribuire (assignment operators)
# sunt folositi pentru a atribui valori variabilelor
# cel mai simplu operator de atribuire este "="
# alti operatori de atribuire compusi ar fi += , -= , *= , /=

my_age = 30
print(my_age)

my_age +=1  # este echivalent cu "my_age = my_age + 1"
print(my_age)

my_age -=2
print(my_age)

my_age *=3
print(my_age)

my_age /=2
print(my_age)

# Operato XOR (se foloseste ^) -> nu se foloseste in Python pentru ridicarea la putere
a = 5 # 0101
b = 3 # 0011
print(a ^ b)

# operatorii de comparatie
print(4 == 4) # returneaza valoare de tip Boolean -> TRUE
print(4 != 4) # != -> ... diferit de ...
print(5 > 3)
print(2 < 1)
print(5 >= 5)
print(3 <= 2)

# operatorii logici (and, or, not)
# sunt folositi pentru a combina anumite conditii booleene

print(4 == 4 and 3 == 3 and 6 == 6)
# in cazul AND toate conditiile trebuie sa fie TRUE pentru ca rezultatul sa fie TRUE
# in cazul AND daca una dintre conditii este FALSE, rezultatul va fi FALSE

print(4 == 4 or 3==4)
# in cazul OR o conditie trebuie sa fie TRUE pentru ca rezultatul sa fie TRUE
# in cazul OR daca nici macar o conditie nu este TRUE, rezultatul va fi FALSE

print(not (4 == 4)) # not(true) = false
print(not(4 == 3)) # not(false) = true

# compararea structurilor de date
# putem compara structuri gen: liste, tuple sau dictionary

# declaram 2 variabile de tip dictionary
my_data = {"age": 18}
your_data = {"age": 18}
print(my_data == your_data)
print(my_data["age"] == your_data["age"])

my_list = [12, 14, 25]
your_list = [12, 14,25]
print(my_list == your_list)
print(my_list[0] == your_list[1])

