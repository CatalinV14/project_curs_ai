from datetime import datetime
import time

# explicatie f-string

name = "John"
age = 35
 # print(f"My name is {name} and I am {age} years old.")       # de scos diezul ca sa mearga printul

# creare lista de dictionare cu filmele aferente

favourite_movies = [
    {
        "title":"Inception",
        "year": 2010,
        "rating": 8.8,
        "description": "A nice movie.",
        "directors": ["Christopher Nolan"],
        "writers": ["Christopher Nolan"],
        "actors": ["Leonardo DiCaprio", "Elliot Page"],
        "genres": ["Action", "Sci-Fi"]
    },
    {
        "title": "The Matrix",
        "year": 1999,
        "rating": 8.7,
        "description": "An interesting movie.",
        "description": "A nice movie.",
        "directors": ["Lana Wachowski"],
        "writers": ["Lana Wachowski"],
        "actors": ["Keanu Reeves", "Jessica Chastain"],
        "genres": ["Action", "Sci-Fi"]
    },
    {
        "title": "Interstellar",
        "year": 2014,
        "rating": 8.6,
        "description": "A great movie.",
        "directors": ["Lana Wachowski"],
        "writers": ["Lana Wachowski"],
        "actors": ["Christian Bale", "Elliot Page"],
        "genres": ["Action", "Sci-Fi"]
    },
    {
        "title": "The Dark Knight",
        "year": 2008,
        "rating": 9.0,
        "description": "A very interesting movie.",
        "directors": ["Lana Wachowski"],
        "writers": ["Lana Wachowski"],
        "actors": ["Christian Bale", "Elliot Page"],
        "genres": ["Action", "Sci-Fi"]
    }
]
 # in Python fiecare fisier .py are o variabila speciala numita _name__
 # daca fisierul e rulat direct (tema) "__name__" va avea valoarea "__main__"
 # daca fisierul e importat in alt fisier .py -> __name__ va avea valoarea numelui modulului
 # codul din blocul if  __name__ = __main__ : se executa doar daca fisierul e rulat direct (nu si cand e importat)

if __name__ == "__main__":
    print(favourite_movies)

    # citim anumite informatii din dictionarele aferente filmelor

    print(f"Title of the first movie: {favourite_movies[0]['title']}")
    print(f"Year of the second movie: {favourite_movies[1]['year']}")
    print(f"Rating of the third movie: {favourite_movies[2]['rating']}")
    print(f"Description of the fourth movie: {favourite_movies[3]['description']}")

    print(f"The lead director of the first movie: {favourite_movies[0]['directors']}")
    print(f"The lead writer of the second movie is: {favourite_movies[1]['writers']}")
    print(f"The lead star of the third movie is: {favourite_movies[2]['actors'][0]}")
    print(f"The main genre of the fourth movie is: {favourite_movies[3]['genres'][0]}")

    # media aritmetica a ratingurilor filmelor
    average_rating = (favourite_movies[0]['rating'] +
                      favourite_movies[1]['rating'] +
                      favourite_movies[2]['rating'] +
                      favourite_movies[3]['rating']
                      ) / 4

    print(average_rating)

    current_year = datetime.now().year  # folosim structura "modul.functie"
    print(current_year)
    average_age = sum([4 * current_year -
                       favourite_movies[0]["year"] -
                       favourite_movies[1]["year"] -
                       favourite_movies[2]["year"] -
                       favourite_movies[3]["year"] ]
                      )/4
    print(average_age)

    # un exemplu cu modulul time (care este diferit de modului datetime)
    print("Acesta este primul string")
    time.sleep(8) # functie care iti intarzie cu 8 secunde urmatorul print
    print("Acesta este al doilea string")

    # dir si help le folosim pentru a afla mai multe despre un modul/functie din python

    print(dir(datetime))
    help(time)

