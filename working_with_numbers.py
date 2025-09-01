import math
import random
import time

from data_types_2 import mixed_list

# functii comune built-in legate de numeere

# functia abs returneaza valoarea absoluta a numarului (pozitiv)
print(abs(-5.5))
print(abs(-5))
print(abs(0))

# functia round face rotunjire
print(round(3.6548754))
print(round(3.6548754,2))

# minim si maxim
print(min(10,20,30))
print(max(10,20,30))

#ridicarea la putere
print(pow(2,3)) # ridicarea la putere - 2 la puterea a 3a
print(2 ** 3)
print(9 ** 0.5) # radical din 9 (radacina patrata)

# suma
print(sum([1,2,3,4,5]))

# ex cu functii din modulul math

print(math.floor(4.6)) # rotunjire in jos
print(math.ceil(4.6))  # rotunjire in sus
print(math.sqrt(9))    # radical din 9
print(math.log(100,10)) # 10 la ce putere ne da 1000

# x este nr pt care calculam logaritmul
# base este baza logaritmului

# nu am pus baza, Python foloseste logaritm natural (baza e = 2.718281828459045)
print(math.log(1000)) # la ce putere e ne va da 1000?

print(math.exp(1)) # ne calculeaza e la puterea x, adica e^x
print(math.exp(4)) # ne calculeaza e^4 = 2.718281828459045 ^ 4
print(math.exp(0)) # orice ridicam la puterea 0 ne va da 1
print(math.exp(-1)) # 1/e

# numere complexe au 2 parti: parte reala + imaginara
# in matematica: z = a + bi
# in Python: z = a +bj
# a este partea reala, b este partea imaginara, i sau j = unitatea imaginara -> i^2 = -1
z = 3 + 4j
print(z.real)
print(z.imag)

print(abs(z)) # modulul nr complex |z| = sqrt(real^2 + imag^2) = sqrt(9+16) = sqrt(25) = 5.0

# functii trigonometrice
print(math.pi)
print(math.sin(math.pi/2)) # sin(pi/2)=1
print(math.cos(0))

# sin si cos se pot deduce pe cadranul trigonometric
# sin(30) = 1/2
# sin(45) = sqrt2/2
# sin(60) = sqrt3/2
# sin(pi/2 - x) = cos(x)
# tan = sin/cos (tangenta)
# cot = cos/sin = 1/tan (cotangenta)

# math.asin(x) = arcsinusul lui x, unghiul in radiani pentru care sin(unghiul respectiv) = x
# math.acos(x) = arccosinusul lui x, unghiul in radiani pentru care cos(unghiul respectiv) = x

x = 1
theta = math.asin(x)  # theta = pi/2
print(theta)

# math.degrees converteste radiani in grade
theta_deg = math.degrees(theta)
print(theta_deg)



# folosim modului built-in random
print(random.randint(1,100)) # alege element integer intre a si b)
print(random.choice([1,2,3,4,5])) # alege un element din lista
print(random.random())  # genereaza un float aleator intre 0.0 si 1.0 (exclusiv 1.0)
print(random.uniform(1,100))    # genereaza un float aleatoriu intre a si b

# amestecarea elementelor dintr-o lista
my_list = [1,2,3,4,5]
random.shuffle(my_list)
print(my_list)

# random.sample(population,k)
# ia un subset de k elemente unice dintr-o secventa
# population poate fi lista, range, tuple

print(random.sample(range(1,100),5))

my_set = {10,20,30,40,50}
sample = random.sample(list(my_set),3)
print(sample)

# functii din random: sample, shuffle, choice nu merg direct pe seturi, deci seturile trebuie convertite in liste

mixed_list = [1,2,"Alice","Bob",3.14,7,"john"]
sample_mixed = random.sample(mixed_list,2)
print("sample din lista mixta: ", sample_mixed)