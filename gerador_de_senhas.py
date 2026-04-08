import random # Importa a bilbioteca random

tamanho = input("qual o tamanho da senha? ")
tamanho = int(tamanho) # Converte o texto para número

letras_maiusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
letras_minusculas = "abcdefghijklmnopqrstuvwxyz"
numeros = "0123456789"
simbolos = "!@#$%&*"

todos_os_caracteres = letras_maiusculas + letras_minusculas + numeros + simbolos
senha = '' # Cria uma variável vazia onde a senha sera montada

for i in range(tamanho):
    caractere = random.choice(todos_os_caracteres) # Sorteia um caráctere aleatorio 
    senha += caractere

print("sua senha é:", senha)