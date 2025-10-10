import random
caracteres= '1234567890qwertyuiopasdfghjklçzxcvbnm!@#$%¨&*()'
comprimento= int(input('Qual será o comprimento da senha?'))
senha= ''
for i in range(comprimento):
    senha += random.choice(caracteres)
print("Senha gerada:", senha)
    
