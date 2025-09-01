
# try-except este folosita pt a trata exceptiile asftel incat programul sa nu se opreasca brusc
# sintaxa:
# try:
#    codul care poate genera o eroare
# except:
#    codul care se executa daca apare eroarea

# try -> pui codul care s-ar putea sa dea eroare
# except -> pui ce sa faca programul daca apare acea eroare

x = 10
y = 0
# print(x/y)  # eroare -> 10/0
# structura simpla try/except -> tratam eroarea ZeroDivisionError
try:
    print(x/y)
except:
    print("aici a aparut o exceptie")


# structura try/except/finally
# ce avem in blocul finally se executa oricum
try:
    print(x/y)
except:
    print("aici a aparut o exceptie")
finally:
    print("se executa oricum")

# tratarea specifica a unei exceptii
try:
    print(x/y)
except ZeroDivisionError:
    print("nu imparti la zero!")


# utilizare try/except pt a rezolva eroare de tip TypeError
a = 10
b = "3"
# print(a/b) # -> type error

try:
    print(a/b)
except:
    print("a aparut o exceptie aici")

# tratarea specifica a unei exceptii
try:
    print(a/b)
except (ZeroDivisionError,TypeError):
    print("nu poti imparti tipuri de date diferite!!!")

# putem folosi if in interiorul blocului except pentru a face verificari suplimentare
try:
    print(x/y)
except ZeroDivisionError:
    if y == 0:
        print("nu poti imparti la 0!")
    else:
        print("alta eroare de divizare")

# IndexError -> apare cand incerci sa accesezi un index ce nu exista
lista = [10,20,30]
try:
    print(lista[5])
except IndexError as e:
    print("indexul este in afara listei",e)

# except as e este o sintaxa gresita
# except IndexError as e este corecta

# KeyError -> folosit pt dictionare
persoane = {"Ana":15,
            "Mihai":12}
try:
    print(persoane["Ion"])
except KeyError as e:
    print("aceasta cheie nu exista in dictionar",e)

# ValueError
try:
    numar = int("abc")
except ValueError as e:
    print("aici a aparut o eroare de tip ValueError",e)

# except TipEroare as e
# TipEroare = tipul erorii (ValueErros, TypeError, etc)
# as e = e contine toate informatiile despre eroarea aparuta