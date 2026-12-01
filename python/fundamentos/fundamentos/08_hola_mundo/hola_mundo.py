    # hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
print("Hola, mundo")




# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"



# a) Usando comas
print("Hola,", nombre)

# b) Usando +
print("Hola, " + nombre)




# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156


# a) Usando comas
print("Hola", numero, "!")


# b) Usando +
print("Hola" + str(numero) + "!")
# BONUS: Corrige el error con conversión de tipos si aparece.




# 4. Imprime "Me encanta comer X e/y Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesa"


# a) Con .format()
print("Me encanta comer {} y {}".format(comida1, comida2))


# b) Con f-string
print(f"Me encanta comer {comida1} y {comida2}")




# Desafío bonus: Usa al menos un método de cadena adicional..
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
print(f"Me encanta comer {comida1.upper()} y {comida2.lower()}")

# Desafio extra:
# Crear una lista con las letras separadas de la palabra
# "parangutirimicuaro".
# Crear 4 variables con palabras utilizando las letras
# de esta lista. utilizando posiciones
# Uniendolas en una frase final.

# A cada palabra hacerle un espacio con " - " utilizando .join()
lista_letras = ["p", "a", "r", "a", "n", "g", "u", "t", "i", "r", "i", "m", "i", "c", "u", "a", "r", "o"]
palabra1 = lista_letras[5] + lista_letras[3] + lista_letras[7] + lista_letras[17]
print(palabra1)
palabra2 = lista_letras[7] + lista_letras[2] + lista_letras[1] + lista_letras[11] + lista_letras[0] + lista_letras[1]
print(palabra2)
palabra3 = lista_letras[1] + lista_letras[7] + lista_letras[2] + lista_letras[1] + lista_letras[0] + lista_letras[1]
print(palabra3)
palabra4 = lista_letras[2] + lista_letras[1] + lista_letras[7] + lista_letras[17] + lista_letras[4]
print(palabra4)

print(f'El {palabra1} pone una {palabra2} y {palabra3} al {palabra4}')