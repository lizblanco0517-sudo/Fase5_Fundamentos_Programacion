# Problema 4: Videoteca digital

# Matriz con la informacion de las peliculas
peliculas = [
    ["Avatar", 2009, 7, "Ciencia ficcion"],
    ["Coco", 2017, 9, "Animacion"],
    ["Encanto", 2021, 9, "Animacion"],
    ["Oppenheimer", 2023, 9, "Drama"],
    ["Titanic", 1997, 8, "Romance"],
    ["Intensamente 2", 2024, 9, "Animacion"],
    ["Dune 2", 2024, 8, "Ciencia ficcion"]
]

calificacion_minima = 8
anio_limite = 2020

# Funcion para contar las peliculas
def contar_peliculas(matriz, calificacion, anio):
    contador = 0

    for pelicula in matriz:
        if pelicula[2] >= calificacion and pelicula[1] >= anio:
            contador = contador + 1

    return contador

# Mostrar el resultado
total = contar_peliculas(peliculas, calificacion_minima, anio_limite)

print("RESULTADO DE LA VIDEOTECA")
print("Cantidad de peliculas que cumplen las condiciones:", total)