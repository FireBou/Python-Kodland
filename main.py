dicionario = {
    'Stalkear' : 'Investigar a vide de alguém',
    'Cringe' : 'algo vergonhoso'
}
while True:   
    word = input('Fale uma palvra que você não conhece:')
    if word in dicionario.keys():
        print(dicionario[word])
    else:
        print('Não conheçemos essa palavra')
    
