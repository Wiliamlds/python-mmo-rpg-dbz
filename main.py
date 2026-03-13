"""
Sistema de Gerenciamento de Guerreiros Dragon Ball Z
Programa Principal
"""

from guerreiros import inicializar_guerreiros
from menu import exibir_menu, limpar_tela
import funcoes


def main():
    """
    Função principal - Loop do programa
    """
    # Inicializar lista de guerreiros
    guerreiros = inicializar_guerreiros()
    
    print("\n" + "🔥" * 30)
    print("Bem-vindo ao Sistema de Gerenciamento de Guerreiros Dragon Ball Z!")
    print("🔥" * 30 + "\n")
    input("Pressione ENTER para começar...")
    
    # Loop principal
    while True:
        limpar_tela()
        opcao = exibir_menu()
        
        # Menu Principal - Condicionais e Loops
        if opcao == "1":
            # Opção 1: Listar Guerreiros
            funcoes.listar_guerreiros(guerreiros)
            input("\n[Pressione ENTER para voltar...]")
        
        elif opcao == "2":
            # Opção 2: Registrar Novo Guerreiro
            funcoes.registrar_guerreiro(guerreiros)
            input("\n[Pressione ENTER para voltar...]")
        
        elif opcao == "3":
            # Opção 3: Enviar para Treinamento
            funcoes.enviar_para_treinamento(guerreiros)
            input("\n[Pressione ENTER para voltar...]")
        
        elif opcao == "4":
            # Opção 4: Simular Batalha
            funcoes.simular_batalha(guerreiros)
        
        elif opcao == "5":
            # Opção 5: Recuperar Energia
            funcoes.recuperar_energia_guerreiro(guerreiros)
            input("\n[Pressione ENTER para voltar...]")
        
        elif opcao == "6":
            # Opção 6: Cofre de Esferas (Recursão)
            funcoes.acessar_cofre_esferas()
        
        elif opcao == "7":
            # Opção 7: Sair
            print("\n" + "="*60)
            print("🙏 Obrigado por usar o Sistema de Gerenciamento de Guerreiros!")
            print("Que o poder esteja sempre com você! 🥋")
            print("="*60 + "\n")
            break
        
        else:
            # Opção inválida
            print("\n❌ Opção inválida! Digite uma opção de 1 a 7.")
            input("[Pressione ENTER para continuar...]")


if __name__ == "__main__":
    main()
