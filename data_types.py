import math # math este un modul built in in Python (doar trebuie importate fisiere .py)
import random # random este un modul built in Python
import pandas as pd
import numpy as np

# Python este un limbaj compilat si interpretat
# Pas 1: compilarea: fisierul .py este transformata intr-un fisier .pyc
# Pas 2: interpretarea: codul este rulat de Python Virtual Machine

# Python este un high level language - sintaxa este simpla si apropiata de limba engleza

# Python este "dynamic type" - nu trebuie sa declari tipul variabilei
# x = 5 (Python stie ca este int), y ="Salut" (Python stie automat ca este string)

# Nu se foloseste ";" ca sa inchidem o expresie (ca in C)
# Comentariile in Python se pun cu "#"

print("Azi avem curs de Python")

x = 1 + 2 + 3 + 4 + 5
print (x)
print(type(x))

# tipul de date None Type
y = None
print(type(y))

# tipul de date "int"
x = 1000
print(x)

# operatii aritmetice
# + adunare
# - scadere
# * inmultire
# ** ridicarea la putere
# / impartire reala (float) - se face impartirea si daca ne da 4.38, se ia doar 4.38
# // impartirea intreaga (doar partea intreaga) - se face impartirea si daca ne da 4.38, se ia doar 4
# % restul impartirii (modulo) - se face impartirea, nu conteaza cat da impartirea, se ia doar restul
# () parantele rotunde - singurele acceptate in expresii matematice in Python

# = este operator de asignare (nu este operator aritmetic)
# == >= <= > < sunt operatori de comparatie (nu sunt operatori aritmetici sau de asignare)

rezultat_1 = 4 * 5 + 3 # in Python se respecta ordinea operatiilor
print(rezultat_1)

rezultat_2 = (9-12) * (3+6)
print(rezultat_2)

# toate cele 3 de mai sunt sunt variabile de tip "int"
a = 5
b = -8
c = 0

rezultat_3 = 15/4 # rezultatul e float
print(rezultat_3)

rezultat_4 = 15//4 # rezultatul e int
print(rezultat_4)

rezultat_5 = 15 % 4
print(rezultat_5)

rezultat_6 = 7//2
print(rezultat_6)

rezultat_7 = 7%2
print(rezultat_7)

rezultat_8 = 2 ** 5 # 2 la a 5-a
print(rezultat_8)

rezultat_9 = 9 ** 0.5 # cand ridicam la puterea 0.5 este fapr radacina patrata a acelui nr (radica)
print(rezultat_9)

rezultat_10 = 16 ** 0.5
print(rezultat_10)

print(math.sqrt(9))
print(math.sqrt(25))
print(math.pi)
print(math.cos(0))

numar = random.randint(a=1,b=100)
print(numar)

# string
# putem folosi ' ' sau " " pentru a defini un string. Recomandarea este sa folosim " "

text1 = 'this is a single-quoted string'
print(text1)
print(type(text1))  # type este o fct built in, ne ajuta sa vedem tipul de date

text2 = "this is a double-quoted string"
print(text2)
print(type(text2))

# text3 = "do not mix it!' nu este o sintaxa corecta

text4 = "this " + "and that" # concatenare de stringuri
print(text4)

# Boolean
cleaned_my_room = True
cleaned_entire_house = False

print(cleaned_my_room)
print(type(cleaned_my_room))
print(cleaned_entire_house)
print(type(cleaned_entire_house))

print(abs(-5)) # abs returneaza valoarea absoluta a unui nr ~(modulul numarului)
print(bin(10)) # bin reprezentarea binara a lui 10
print(bin(7))
print(hex(7)) # hex reprezentarea hexazecimala

x = "hello" # reprezentarea binara a unui string
for char in x:
    print(f"{char} -> {ord(char)} -> {bin(ord(char))}")

print(len(x))   # len este o fct de tip built in cu ajutorul careia vedem lungimea stringului

