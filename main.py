
peliculas = [
    {"titulo": "Ran" , "anio": 1985 , "director": "Akira Kurosawa", "Genero": "Drama", "Puntaje": 9.0},
    {"titulo": "Its a wonderful life" , "anio": 1946 , "director": "Frank Capra", "Genero": "Romance", "Puntaje": 10},
    {"titulo": "Cure" , "anio": 1997 , "director": "Kiyoshi Kurosawa", "Genero": "Thriller", "Puntaje": 9.0},
]

def listar_peliculas():
        for p in peliculas:
            print(f"Titulo = {p['titulo']} | Director = {p['director']} | anio de estreno = {p['anio']}") 


listar_peliculas()