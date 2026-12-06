import sqlite3

def nombre_peliculas():
    con = sqlite3.connect("database.sqlite")
    cursor = con.cursor()
    cursor.execute("SELECT titulo FROM Movies")
    peliculas = cursor.fetchall()
    con.close()
    lista_titulos = []
    for pelicula in peliculas:
        lista_titulos.append(pelicula[0])
    return lista_titulos

print(nombre_peliculas())