import sqlite3

con = sqlite3.connect("database.sqlite")

with open("scheme.sql", encoding="utf-8") as f:
    con.executescript(f.read())

for fila in con.execute("SELECT * FROM Movies"):
    print(fila)

con.close()