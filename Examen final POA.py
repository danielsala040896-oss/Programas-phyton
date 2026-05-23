#Nombre del estudiante: Daniel Fernando Salazar joaqui
#Grupo: 213022_564
#Ejercicio: Literal 4
#Codigo fuente: Autoria propia

peliculas = [
    ["Avatar", 2022, 9, "Ciencia Ficcion"],
    ["Batman", 2021, 8, "Accion"],
    ["Titanic", 1997, 10, "Drama"],
    ["Rapido y Furioso 5", 2011, 8, "Accion"],
    ["Jumanji", 2017, 8, "Aventura"],
    ["Joker", 2019, 8, "Drama"],
    ["Mario Bros", 2023, 7, "Animacion"],
    ["Tierra de osos", 2003, 8, "Animacion"],
    ["Frozen", 2013, 8, "Animacion"],
    ["Avengers: Endgame", 2019, 10, "Ciencia Ficcion"]

]

def contar_titulos(Matriz, ano, calificacion):
    contador = 0
    for pelicula in Matriz:
        if pelicula[1] >= ano and pelicula[2] >= calificacion:
            contador += 1
    return contador

ano = int(input("Ingrese el año mínimo: "))
calificacion = int(input("Ingrese la calificación mínima: "))
resultado = contar_titulos(peliculas, ano, calificacion)
print("Cantidad encontrada: ", resultado)



1