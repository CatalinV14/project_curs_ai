"""
Acest fisier contine practici bune de scriere.
Nume: Catalin
Data: 01-09-2025
"""



# variabilele trebuie sa contina litere mici, daca avem mai multe cuvinte, separate cu _
student_count =  15
total_number_of_products = 56
# de evitat anumite nume vagi, generice sau abrevieri excesive
# ex de evitat: a,b,c,var,x,data


# constantele se scriu conventional cu majuscule pentru a le distinge de variabile
# ex: MAX_SIZE, DEFAULT_COLOR
MAX_SIZE = 100
DEFAULT_COLOR = "red"

# poate fi si o lista considerata constanta

# functii - folosim litere mici separate de prin _
# ex: calculate_total, print_report
# de evitat nume vagi -> func, do_something, create_something

# Clase - o clasa este un sablon pentru crearea obiectelor
# numele claselor trebuie sa inceapa cu litera mare; daca sunt 2 cuvinte, fiecare incepe cu litera mare
# ex: StudentProfile, InventoryManager
# obioectele trebuie trecute cu litera mica
# student_1 = StudentProfile() - obiectul student_1 este instanta clasei StudentProfile()

# foloseste 4 spatii pentru indentare (standard Python)
# nu supra-comenta cod simplu si nu scrie comentarii redundante


# docstring-uri
# se scriu intre """ """
# servesc pentru documentarea functiilor, claselor sau modulelor
# sunt accesibile la runtime, de ex cu help()
"""
Calculeaza aria unui cerc
"""

def calculate_area(raza):
    """Calculeaza aria unui cer
    :param raza: raza cercului
    :return: aria cercului
    """
    return 3.14159 * raza ** 2
help(calculate_area)

# foloseste spatiu in jurul operatorilor si dupa virgule
items = [1, 2, 3, 4, 5, 6]
age = 18
total = age + 5

# foloseste conditii clare si explicite la structuri if
# ex: if age >=18:
# evita conditii complicate sau if-uri foarte impricate
# evita: if(age >=18 and age <65) or (membership and not banned) and (score > 100)
# codul e greu de citit si de intretinut
# trebuie sa analizezi fiecare parte ca sa intelegi logica + creste riscul de erori

# foloseste "list comprehension" pentru transformari simple de date
# ex: [x ** 2 for x in numbers]
# evita comprehensions complexe sau intricate (dificil de citit)

# foloseste try-except pentru erori asteptate
# nu captura toate exceptiile, fii specific cu toate tipurile de exceptii

# la crearea de functii da nume foarte sugestive