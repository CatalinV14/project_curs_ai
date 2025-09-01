
# Dictionaries
# asociaza chei unice cu valori corespunzatoare (structura key + value)
# se foloseste { } pentru declarare si ":" pentru separare key/value
# cheile pot fi: int, float, str, bool, tuple
# valorile pot fi: int, floar, str, bool, list, dict, set, None

person = {
    "name":"Catalin",
    "age": 31
}

print(person["name"])
print(person["age"])

product = {
    "name":"Laptop",
    "price":3500,
    "in_stock": True
}
print(product)

# List
# sunt create folosind []
# elementele dintr-o lista sunt separate cu "," (virgula)
# indexul dintr-o lista se numara de la 0 (o lista cu 7 elemente are indexul 0-6)

shopping_list = ["banana", 'bread',"oat milk"]    # o lista cu 3 elemente de tip string
print(shopping_list)
print(shopping_list[0])     # aici luam primul element din lista

numbers = [35,8,12,6]       # o lista cu elemente de tip integer
print(numbers)
print(numbers[1])

mixed_list = [35, "milk", 12, "sugar", 36.6]     # o lista mixta, str si floats
print(mixed_list)
print(type(mixed_list))
print(len(mixed_list))

# Sets
# seturile se creeaza cu {}
# elemenetele unui set sunt unice si neordonate (nu se acceseaza prin index)

fruits = {"apple","banana","cherry"}      # set cu 3 fructe distincte

lst = [1,2,3,2,4,1,5]
set_fara_duplicate = set(lst)    # folosim "set"
print(set_fara_duplicate)

lst_descr = sorted(set_fara_duplicate, reverse = True)   # varianta pentru sortarea descrescatoare
print(lst_descr)

# print(set_fara_duplicate[1]) un set nu are indexare (cum are o lista)

numbers = {1,2,2,2,2,3,4,4,5}
print(numbers)


# TUPLE
# se declara folosind ()
# datele sunt ordonate + imutabile (le-am declarat o data si nu mai pot fi modificate)
# in tuple elementele trebuie sa fie despartite de virgula

fruits_2 = ("apple", "banana","cherry")
# a = ("single element")   # nu este sintaxa corecta pentru tuple, va fi de fapt un string
one_element_tuple = ("single element", )
print(one_element_tuple)
print(type(one_element_tuple))

print(fruits_2[0])

mixed_tuple = (42,3.14,"apple",("banana","cherry"))   # un set care are int + float + string + tuple
print(mixed_tuple[3])
print(mixed_tuple[3][0])  # luam elementul de la index 3 si din tuple de la index 0


