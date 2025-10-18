print("¡Bienvenido al diccionario de memes!")
print("Podrás consultar el significado de algunas palabras populares en internet.")
print("Escribe las palabras en MAYÚSCULAS.\n")

meme_dict = {
    "LOL": "Una respuesta a algo gracioso",
    "CRINGE": "Algo raro o embarazoso",
    "ROFL": "Una respuesta a una broma",
    "SHEESH": "Ligera desaprobación",
    "CREEPY": "Extraño o siniestro",
    "AGGRO": "Ponerse agresivo o enojado"
}

for i in range(5):
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
    if word in meme_dict.keys():
        print(word, ":", meme_dict[word], "\n")
    else:
        print("Esa palabra no está en el diccionario.\n")

print("¡Gracias por usar el diccionario de memes!")
