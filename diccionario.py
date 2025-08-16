meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "un termico sarcastico",
            "NOOB": "jugador novato",
            "MANCO": "jugador muy malo en cierta cosa",
            "TROLLEADO": "caer en una trampa ya sea linguistica o fisica",
            "SIGMA": "usualmente un hombre que hizo algo respetable"
            }
word = input("Escribe una palabra que no entiendas:").upper()

if word in meme_dict.keys():
    print("significado:", meme_dict[word])
else:
    print("esa palabra no esta en el dicionario")








