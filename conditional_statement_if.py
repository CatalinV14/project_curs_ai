
# o instructiune simpla if care nu contine else
# sintaxa este "if conditie: ce se va executa daca acea conditie este True"
if 1 == 1:
    print("Conditia este adevarata")

# acest cod nu se va executa (conditia este Falsa si nu avem o structura if/else)
if 1 == 2:
        print("Conditia este adevarata")

# instructiunea "else" ofera un bloc altenativ de cod, executat daca conditia din "if" nu este indeplinita

if "hello" == "ciao":    # conditia este falsa, deci se va merge pe else
    print("Conditia este adevarata")
else:
    print("Conditia este falsa")

print("hello")

x = 15
y = 10

if x > 10:    # conditia este true
    print("x este mai mare decat 10")

if x > y:
    print("x este mai mare decat y")


# compararea valorilor din dictionare

person1 = {
    "name":"Anna",
    "age": 19
}
person2 = {
    "name":"Nora",
    "age": 19
}

if person1["age"] == person2["age"]:
    print("Anna si Nora au aceeasi varsta.")
else:
    print("Anna si Nora nu au aceeasi varsta.")


# operatorii logici (and, or, not)

if person1["age"] == person2["age"] and person1["name"] != person2["name"]:
    print("Au aceeasi varsta, dar numele sunt diferite")

# a2a varianta de rezolvare: conditii extrase in variabile, pentru claritate
# same_age si different_name sunt boolean
same_age = person1["age"] == person2["age"]
differenr_name = person1["name"] != person2["name"]

if same_age and differenr_name:
    print("Fetele au aceeasi varsta, dar nume diferite")


# compararea elementelor dintr-o lista

my_shopping_list = ["apple","apple"]

if my_shopping_list[0] == my_shopping_list[1]:
    print("Primele 2 produse din lista sunt identice")

# conditii multiple
x = 45

if x % 3 == 0 and x % 5 == 0:
    print("x este multiplu de 3 si 5")
elif x % 3 == 0:
    print("x este multiplu de 3")
elif x % 5 == 0:
    print("x este multiplu de 5")
else:
    print("x NU este multiplu de 3 si 5")


# verificari conditionale in liste si dict

animals = [
    {
        "name":"Mango",
        "type":"dog",
        "age":7
    },
    {
        "name":"Berry",
        "type":"cat",
        "age":12
    },
    {
        "name": "Mango",
        "type": "dog",
        "age": 16
    }
]
print(animals)

if animals[1]["type"] == "dog":
    print("primul animal este un caine")
else:
    print("primul animal nu este un caine")


# cand avem and, toate conditiile trebuie sa fie True ca sa ne dea rezultatul True
if animals[0]["type"] == "dog" and animals[1]["type"] == "dog" and animals[2]["type"] == "dog":
    print("toate animalele din lista sunt caini (dog)")
else:
    print("nu toate animalele din lista sunt caini")



