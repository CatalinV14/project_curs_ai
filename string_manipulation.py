# functii de baza pentru string-uri
text = "Hello"
print(len(text))

# transforma un nr integer in string
number = 458
print(str(number))

# metode pentru string-uri (apelate cu .)
# .upper() - toate litere devin mari

text = "Python is a great programming language."
print(text.upper())

# .lower() - toate literele devin mici
text_2 = "Python is a great programming language."
print(text_2.lower())

# .capitalize() = prima litera devine mare
text_3 = "python is a great programming language."
print(text_3.capitalize())

# cauta un substring in string-ul pe care il dam noi
# .find(substring)
# sintaxa = string.find(substring, start, end) - start/end sunt optionali
text_4 = "It's a nice day"
print(text_4.find("nice"))    # returneaza 7 -> indexul primului caracter unde incepe substring-ul - indexul se ia din string-ul principal
print(text_4.find("good"))    # daca nu se gaseste, ne returneaza -1
print(text_4.find("nice", 9))  # returneaza -1, cautarea lui incepe de la index 9
print(text_4.find("nice",4,11))
# tot substring-ul trebuie sa fie intre start si end

print("acesta este un text".upper())

print(text_4.find("nice",0))

# replace() este o metoda care inlocuieste un substring cu un alt substring
# sintaxa = string.replace(old, new, count) - old/new sunt obligatorii, count este optional
text_5 = "We learn Python fast.learn"
print(text_5.replace("learn","study",2))        # count = 1 inlocuieste prima aparitie
# print(f"Text nou: {text_5.replace("learn","study",1)}")


# .startwith(substring)
# verifica daca un string incepe cu un anumit substring
text_6 = "We like Python"
print(text_6.startswith("We")) # returneaza boolean: True sau False

# .endswith(substring)
# verifica daca un string se incheie cu un anumit substring
# tine cont de litere mari si mici
text_7 = "Python is fun"
print(text_7.endswith("fun")) # true
print(text_7.endswith("Fun")) # false

