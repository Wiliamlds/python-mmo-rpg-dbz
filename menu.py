"""
Módulo de Menu
Interface do usuário - Menu principal interativo
"""


def exibir_menu():
    """
    Exibe o menu principal do sistema
    
    Returns:
        str: Opção escolhida pelo usuário
    """
    print("\n" + "="*60)
    print("🥋 SISTEMA DE GERENCIAMENTO DE GUERREIROS DRAGON BALL Z 🥋")
    print("="*60)
    print("\n1. 📋 Listar Guerreiros")
    print("2. 📝 Registrar Novo Guerreiro")
    print("3. 🏋️  Enviar para Treinamento")
    print("4. ⚡ Simular Batalha")
    print("5. 💤 Recuperar Energia de Guerreiro")
    print("6. 🐉 Acessar Cofre de Esferas (Desafio Recursivo)")
    print("7. 🚪 Sair")
    print("\n" + "="*60)
    
    opcao = input("Escolha uma opção: ").strip()
    return opcao


def limpar_tela():
    """
    Limpa a tela do terminal
    """
    import os
    os.system('cls' if os.name == 'nt' else 'clear')
