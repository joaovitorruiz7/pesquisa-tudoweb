# Empresa: TudoWeb
# Objetivo: Pesquisa de satisfação de atendimento ao cliente

# Inicialização das variáveis de contagem
quantidade_excelente = 0
quantidade_ruim = 0

print("--- PESQUISA DE OPINIÃO TUDOWEB ---")

# Estrutura de repetição para coleta de dados de 50 entrevistados
for i in range(1, 51):
    print(f"\nEntrevistado nº {i}")
    
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    
    print("Avaliação: 1-EXCELENTE | 2-BOM | 3-RUIM")
    opiniao = int(input("Sua resposta: "))

    # Estruturas de decisão para processamento dos dados
    if opiniao == 1:
        quantidade_excelente += 1
    elif opiniao == 3:
        quantidade_ruim += 1

# Exibição dos dados consolidados
print("\n" + "="*35)
print("RELATÓRIO FINAL DE ATENDIMENTO")
print(f"Respostas EXCELENTE: {quantidade_excelente}")
print(f"Respostas RUIM: {quantidade_ruim}")
print("="*35)