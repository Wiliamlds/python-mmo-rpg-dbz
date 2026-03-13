"""
Módulo de Funções do Sistema
Contém funções para operações com guerreiros
"""

import random
from guerreiros import Guerreiro


def registrar_guerreiro(lista_guerreiros):
    """
    Registra um novo guerreiro no sistema
    
    Args:
        lista_guerreiros (list): Lista de guerreiros
    """
    print("\n" + "="*50)
    print("📝 REGISTRAR NOVO GUERREIRO")
    print("="*50)
    
    nome = input("Digite o nome do guerreiro: ").strip()
    
    # Validar nome
    if not nome:
        print("❌ Erro: Nome não pode estar vazio!")
        return
    
    # Verificar se guerreiro já existe
    if any(g.nome.lower() == nome.lower() for g in lista_guerreiros):
        print(f"❌ Erro: {nome} já está registrado!")
        return
    
    try:
        nivel_poder = int(input("Digite o nível de poder (1-9999): "))
        
        # Validar nível de poder
        if not (1 <= nivel_poder <= 9999):
            print("❌ Erro: O nível de poder deve estar entre 1 e 9999!")
            return
        
        energia = int(input("Digite a energia inicial (0-100): "))
        
        # Validar energia
        if not (0 <= energia <= 100):
            print("❌ Erro: A energia deve estar entre 0 e 100!")
            return
        
        novo_guerreiro = Guerreiro(nome, nivel_poder, energia)
        lista_guerreiros.append(novo_guerreiro)
        print(f"\n✅ Guerreiro {nome} registrado com sucesso!")
        
    except ValueError:
        print("❌ Erro: Digite um número válido!")


def listar_guerreiros(lista_guerreiros):
    """
    Exibe todos os guerreiros registrados
    
    Args:
        lista_guerreiros (list): Lista de guerreiros
    """
    print("\n" + "="*80)
    print("⚔️  LISTA DE GUERREIROS")
    print("="*80)
    
    if not lista_guerreiros:
        print("❌ Nenhum guerreiro registrado!")
        return
    
    print(f"{'#':<5} {'Nome':<15} {'Nível Poder':<15} {'Energia':<10} {'Status':<15}")
    print("-" * 80)
    
    for i, guerreiro in enumerate(lista_guerreiros, 1):
        print(f"{i:<5} {guerreiro.nome:<15} {guerreiro.nivel_poder:<15} {guerreiro.energia}%{'':<8} {guerreiro.status:<15}")
    
    print("="*80)


def enviar_para_treinamento(lista_guerreiros):
    """
    Envia um guerreiro para treinamento
    
    Args:
        lista_guerreiros (list): Lista de guerreiros
    """
    if not lista_guerreiros:
        print("❌ Nenhum guerreiro disponível!")
        return
    
    listar_guerreiros(lista_guerreiros)
    
    try:
        escolha = int(input("\nDigite o número do guerreiro (0 para voltar): "))
        
        if escolha == 0:
            return
        
        if not (1 <= escolha <= len(lista_guerreiros)):
            print("❌ Erro: Escolha inválida!")
            return
        
        guerreiro = lista_guerreiros[escolha - 1]
        
        print("\n" + "="*50)
        print("🏋️ TIPOS DE TREINAMENTO")
        print("="*50)
        print("1. Combate (Ganho: +150 NP, Custo: 30 energia)")
        print("2. Meditação (Ganho: +100 NP, Custo: 20 energia)")
        print("3. Carga Energética (Ganho: +50 NP, Custo: 15 energia)")
        print("0. Voltar")
        
        tipo_escolha = input("\nEscolha o tipo de treinamento: ").strip()
        
        tipos_treino = {
            "1": "Combate",
            "2": "Meditação",
            "3": "Carga Energética"
        }
        
        if tipo_escolha not in tipos_treino:
            if tipo_escolha == "0":
                return
            print("❌ Erro: Escolha inválida!")
            return
        
        tipo = tipos_treino[tipo_escolha]
        
        if guerreiro.treinar(tipo):
            print(f"\n✅ {guerreiro.nome} está {tipo.lower()}!")
            print(f"   Novo nível de poder: {guerreiro.nivel_poder}")
            print(f"   Energia restante: {guerreiro.energia}%")
        else:
            print(f"\n❌ {guerreiro.nome} não tem energia suficiente para {tipo.lower()}!")
    
    except ValueError:
        print("❌ Erro: Digite um número válido!")


def simular_batalha(lista_guerreiros):
    """
    Simula uma batalha entre dois guerreiros
    
    Args:
        lista_guerreiros (list): Lista de guerreiros
    """
    if len(lista_guerreiros) < 2:
        print("❌ Erro: É necessário pelo menos 2 guerreiros para uma batalha!")
        return
    
    listar_guerreiros(lista_guerreiros)
    
    try:
        escolha1 = int(input("\nDigite o número do primeiro guerreiro: "))
        escolha2 = int(input("Digite o número do segundo guerreiro: "))
        
        if escolha1 == escolha2:
            print("❌ Erro: Escolha guerreiros diferentes!")
            return
        
        if not (1 <= escolha1 <= len(lista_guerreiros)) or not (1 <= escolha2 <= len(lista_guerreiros)):
            print("❌ Erro: Escolha inválida!")
            return
        
        guerreiro1 = lista_guerreiros[escolha1 - 1]
        guerreiro2 = lista_guerreiros[escolha2 - 1]
        
        print("\n" + "="*60)
        print("⚡ SIMULAÇÃO DE BATALHA")
        print("="*60)
        print(f"\n🥊 {guerreiro1.nome} (NP: {guerreiro1.nivel_poder}) vs {guerreiro2.nome} (NP: {guerreiro2.nivel_poder})")
        print("\n🔥 BATALHA INICIADA! 🔥")
        
        # Determinar vencedor baseado no nível de poder
        if guerreiro1.nivel_poder > guerreiro2.nivel_poder:
            vencedor = guerreiro1
            perdedor = guerreiro2
        elif guerreiro2.nivel_poder > guerreiro1.nivel_poder:
            vencedor = guerreiro2
            perdedor = guerreiro1
        else:
            # Se igual, vencedor aleatório
            if random.choice([True, False]):
                vencedor = guerreiro1
                perdedor = guerreiro2
            else:
                vencedor = guerreiro2
                perdedor = guerreiro1
        
        # Atualizar energia
        vencedor.energia = max(vencedor.energia - 10, 0)
        perdedor.energia = max(perdedor.energia - 30, 0)
        
        # Exibir resultado
        print(f"\n🏆 VENCEDOR: {vencedor.nome}!")
        print(f"❌ PERDEDOR: {perdedor.nome}")
        print(f"\n{vencedor.nome} agora possui {vencedor.energia}% de energia")
        print(f"{perdedor.nome} agora possui {perdedor.energia}% de energia")
        
        input("\n[Pressione ENTER para continuar...]")
    
    except ValueError:
        print("❌ Erro: Digite um número válido!")


def recuperar_energia_guerreiro(lista_guerreiros):
    """
    Recupera energia de um guerreiro
    
    Args:
        lista_guerreiros (list): Lista de guerreiros
    """
    if not lista_guerreiros:
        print("❌ Nenhum guerreiro disponível!")
        return
    
    listar_guerreiros(lista_guerreiros)
    
    try:
        escolha = int(input("\nDigite o número do guerreiro para recuperar energia (0 para voltar): "))
        
        if escolha == 0:
            return
        
        if not (1 <= escolha <= len(lista_guerreiros)):
            print("❌ Erro: Escolha inválida!")
            return
        
        guerreiro = lista_guerreiros[escolha - 1]
        guerreiro.descansar()
        
        print(f"\n✅ {guerreiro.nome} descansou e recuperou toda sua energia!")
        print(f"   Energia atual: {guerreiro.energia}%")
    
    except ValueError:
        print("❌ Erro: Digite um número válido!")


def cofre_esferas_recursivo(nivel=1, max_nivel=5, preco_acumulado=0):
    """
    Desafio recursivo: Cofre de Esferas do Dragão
    O guerreiro abre esferas aninhadas e ganha recompensas
    
    Args:
        nivel (int): Nível atual (começa em 1)
        max_nivel (int): Profundidade máxima do cofre
        preco_acumulado (int): Prêmio acumulado
    
    Returns:
        int: Prêmio total obtido
    """
    print(f"\n{'  ' * (nivel-1)}🔮 Esfera Nível {nivel}")
    
    # Case base: atingiu profundidade máxima
    if nivel == max_nivel:
        premio_base = random.randint(100, 500)
        premio_final = preco_acumulado + premio_base
        print(f"{'  ' * (nivel-1)}✨ Você encontrou a esfera suprema!")
        print(f"{'  ' * (nivel-1)}🎁 Prêmio: +{premio_base} pontos de experiência!")
        return premio_final
    
    # Recursive case: continua abrindo
    premio_esfera = random.randint(50, 150)
    print(f"{'  ' * (nivel-1)}✨ Você ganhou +{premio_esfera} pontos!")
    
    # Pergunta se quer continuar
    continuar = input(f"{'  ' * (nivel-1)}Deseja abrir a próxima esfera? (s/n): ").strip().lower()
    
    if continuar == 's':
        # Recursão
        return cofre_esferas_recursivo(nivel + 1, max_nivel, preco_acumulado + premio_esfera)
    else:
        print(f"{'  ' * (nivel-1)}🎁 Prêmio total: {preco_acumulado + premio_esfera} pontos!")
        return preco_acumulado + premio_esfera


def acessar_cofre_esferas():
    """
    Acesso ao Cofre de Esferas do Dragão - Desafio Recursivo
    """
    print("\n" + "="*60)
    print("🐉 COFRE DE ESFERAS DO DRAGÃO 🐉")
    print("="*60)
    print("\nVocê descobriu um cofre com esferas aninhadas!")
    print("Quanto mais fundo você ir, maior o prêmio!")
    print("Mas procure: pode perder tudo se sair no meio do caminho!\n")
    
    input("[Pressione ENTER para começar...]")
    
    premio_final = cofre_esferas_recursivo()
    print(f"\n🎉 FIM DO DESAFIO! Prêmio total: {premio_final} pontos de experiência!")
    input("\n[Pressione ENTER para voltar...]")
