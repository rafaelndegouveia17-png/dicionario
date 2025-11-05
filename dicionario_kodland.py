import time

meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            "VDD" : "abreviação da palavra verdade ",
            "BISCOITAR" : "postar algo apenas para chamar a atenção",
            "HATER" : "pessoa que está constantemente criticando os outros",
            "VLW" : "abreviação da palavra valeu ",
            }
print('Ola bem vindo ao dicionario')
time.sleep(1)
print('*')
b = 's'
while True:
    if b == 's':
        q1 = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas) digite OK para parar para ver a lista de palavras digite 'L':")
        print('*')
        print('*')
        if q1 == 'OK':
            b = 'n'
            
        elif q1 in meme_dict.keys():
            ponto = '.'
            print('prucurando')
            for i in range(11):
                ponto = ponto + '.'
                print(ponto)
                time.sleep(0.7)
            print("Achado :)")
            print("*")
            print(meme_dict[q1])
            print('*')
            print('*')
            time.sleep(1)
            
        elif q1 == 'L':
            achar = 0
            print('*')
            
            for y in range(100):
                achar += 1 
                print(achar,'%')
                time.sleep(0.2)
            print('*')
            time.sleep(0.2)
            print('Busca concluida Total achado:',len(meme_dict))
            print('*')
            print(meme_dict.keys())
            for u in range(4):
                print('*')
            
        else:
            print('palavra não encontrada')
    elif b == 'n':
        print('Parando execução')
