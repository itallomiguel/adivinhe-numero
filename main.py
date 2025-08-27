import random

numero_secreto = random.randint(1, 10)
chute = 0
dificuldade = 0
chances = 0

print("Bem vindo ao jogo de adivinhação!\n")
print("1. dificil")
print("2. normal")
print("3. fácil\n")
dificuldade = int(input("Escolha um nivel de dificuldade: \n"))
chances = (dificuldade + 1)
print("Muito bem! Você tem", chances, "chances. Vamos começar o jogo!")

i = 1
while i <= chances:
    chute = int(input("Insira um número de 1 a 10: "))
    if chute == numero_secreto:
        print("\n Parabéns! Você conseguiu!")
        break
    if chute < numero_secreto:
        print("\n O número secreto é maior do que o digitado!")
    else:
        print("\n O número secreto é menor do que o digitado!")
    chances -= 1
    print("Restam ", chances, " chances.\n")
