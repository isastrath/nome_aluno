# Nome predefinido no programa
nome_predefinido = "João Silva"

# Contador de tentativas
tentativas_max = 6
tentativa = 1

# Função para entrada letra por letra
def entrada_letra_por_letra():
    nome = ""
    print("Digite o nome letra por letra (pressione Enter após cada letra).")
    print("Quando terminar, digite 'fim' e pressione Enter.")
    while True:
        letra = input("Digite uma letra (ou 'fim' para concluir): ")
        if letra.lower() == "fim":
            break
        if len(letra) == 1:
            nome += letra
        else:
            print("Por favor, digite apenas uma letra por vez.")
    return nome

# Loop para até 6 tentativas
while tentativa <= tentativas_max:
    # Pergunta o modo de entrada
    modo = input(f"Tentativa {tentativa}/{tentativas_max} - Escolha o modo de entrada (1 - Nome completo, 2 - Letra por letra): ")
    
    # Obtém o nome digitado com base no modo escolhido
    if modo == "1":
        nome_digitado = input("Digite o nome completo do aluno: ")
    elif modo == "2":
        nome_digitado = entrada_letra_por_letra()
    else:
        print("Modo inválido! Use '1' para nome completo ou '2' para letra por letra.")
        continue
    
    # Verifica se os nomes são iguais
    if nome_digitado == nome_predefinido:
        print("Parabéns! O nome digitado é igual ao nome predefinido!")
        break
    else:
        print(f"O nome digitado ('{nome_digitado}') é diferente do nome predefinido.")
    
    # Incrementa a tentativa
    tentativa += 1

# Mensagem caso as tentativas se esgotem
if tentativa > tentativas_max:
    print("Você esgotou todas as tentativas. O nome correto era:", nome_predefinido)