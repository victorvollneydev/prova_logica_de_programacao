usuario_correto = "admin"
senha_correta = "1234"
tentativas = 3

for i in range(tentativas):
    usuario = input("Digite o nome de usuário: ")
    senha = input("Digite a senha: ")

    if usuario == usuario_correto and senha == senha_correta:
        print(f"Bem-vindo, {usuario}!")
        break
    else:
        restantes = tentativas - (i + 1)
        if restantes > 0:
            print(f"Credenciais incorretas. Você ainda tem {restantes} tentativa(s).")
        else:
            print("\nTentativas esgotadas.")