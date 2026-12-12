print("hola tu objetivo hoy es pasarme un texto y lograr identificar la cantidad de palabras, cuantas veces se repite cada palabra, ignora las palabras con" \
"menos de 4 letras y muestre de menor a mayor las 5 palabras mas repetidas")

print("ingrese el texto: ")
respuesta = input()

palabras = respuesta.lower().split()

def contar_palabras(palabras):
    contador = 0;
    for palabra in palabras:
        if palabra:
            contador += 1
        else:
            continue
    return contador
print(f"la cantidad de palabras: {contar_palabras(palabras)}")

def cuantas_veces_se_dijo_esta_palabra(palabras):
    conteos = {}
    for palabra in palabras:
        if len(palabra) >= 4:
            conteos[palabra] = conteos.get(palabra,0)+1;
    return conteos


funcion2 = cuantas_veces_se_dijo_esta_palabra(palabras)
print(funcion2)

def top_5(funcion2):
    ordenadas = sorted(funcion2.items(), key=lambda item:item[1], reverse=True) [:5]
    return ordenadas

resultado_top = top_5(funcion2)
print("las 5 mas repetidas", resultado_top)