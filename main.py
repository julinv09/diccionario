meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "SIX-SEVEN":"niño gritando fuera de contexto",
            "BTW":"dejalo asi",
            "MILI PILI":"chica-fresa, chica-pupy, chica-gomela",
            "LA CHIRIS":"algo imposible",
            "GHOSTEAR":"desaparecer sin dar explicaciones"
            }
for i in range(5):
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
    lista_llaves = meme_dict.keys()
    if word in lista_llaves:
        print(meme_dict[word])
       
    else:
        print("esta palabra no existe")
