# creeaza o variabila cu valoare de tip string

this_text = "Hello, this is the text."
def log_into_terminal():
    print(this_text)
log_into_terminal()

# variabile locale

def log_into_terminal():
    local_text = "This is a local text."
    print(this_text)
    print(local_text)
log_into_terminal()
# functia another_function apeleaza log_into_terminal
def another_function():
    log_into_terminal()
another_function()

# functia log_into_terminal poate fi atribuita unei valori
third_function = log_into_terminal()
third_function  #executa functia atribuita

# functie in functie
def log_into_terminal():
    local_text = "Local text in principal function"

    def fourth_function():
        print("hello from fourth function")

    print(this_text)
    print(local_text)
    fourth_function()    #apelam functia interna


# apelam prima functie in cea de a 2a
def log_into_terminal_2(message):
    print(f"Mesaj primit: {message}")

def another_function_2():
    log_into_terminal_2("Hello from this function")
another_function_2()

# functia greetings returneaza un mesaj personalizat
def greetings(name):
    return f"Hello {name}"

print(greetings("Ana"))
print(greetings("Ion"))