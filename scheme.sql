    
DROP TABLE IF EXISTS Movies;

CREATE TABLE Movies (
    id INTEGER PRIMARY KEY,
    titulo TEXT NOT NULL,
    director TEXT NOT NULL,
    anio_lanzamiento INTEGER NOT NULL,
    genero TEXT NOT NULL
);

INSERT INTO Movies (id, titulo, director, anio_lanzamiento, genero) VALUES
(1, 'Inception', 'Christopher Nolan', 2010, 'Science Fiction'),
(2, 'The Godfather', 'Francis Ford Coppola', 1972, 'Crime'),
(3, 'Pulp Fiction', 'Quentin Tarantino', 1994, 'Crime'),
(4, 'The Shawshank Redemption', 'Frank Darabont', 1994, 'Drama'),
(5, 'The Dark Knight', 'Christopher Nolan', 2008, 'Action');