import secrets
import string
import time
import os

def limpar_tela():
    # Limpa o terminal para dar o efeito de troca de aba
    os.system('cls' if os.name == 'nt' else 'clear')

caracteres = string.ascii_letters + string.digits + string.punctuation

while True:
    try:
        print("=" * 30)
        print("=======Gerador de Senhas======")
        print("=" * 30)
        quantidade = int(input("Digite apenas números: "))
        break  
    except ValueError:
        print("Erro! Por favor, digite apenas números válidos.")
        time.sleep(3)
        limpar_tela()

print(f"Número digitado com sucesso: {quantidade}")

senha_segura = ''.join(secrets.choice(caracteres) for _ in range(quantidade))

print(f"\nSenha gerada com {quantidade} caracteres: {senha_segura}")
time.sleep(5)
limpar_tela()