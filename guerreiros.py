"""
Módulo de Guerreiros Dragon Ball Z
Define a classe Guerreiro e personagens iniciais
"""


class Guerreiro:
    """Classe que representa um guerreiro no universo Dragon Ball Z"""
    
    def __init__(self, nome, nivel_poder, energia=100):
        """
        Inicializa um guerreiro com nombre, nível de poder e energia
        
        Args:
            nome (str): Nome do guerreiro
            nivel_poder (int): Nível de poder (1-9999)
            energia (int): Energia atual (0-100)
        """
        self.nome = nome
        self.nivel_poder = nivel_poder
        self.energia = energia
        self.status = "Disponível"
        self.experiencia = 0
    
    def exibir_info(self):
        """Retorna informações formatadas do guerreiro"""
        return f"{self.nome} | NP: {self.nivel_poder} | Energia: {self.energia}% | Status: {self.status}"
    
    def treinar(self, tipo_treino):
        """
        Realiza um treinamento que aumenta o nível de poder
        
        Args:
            tipo_treino (str): "Combate", "Meditação" ou "Carga Energética"
        """
        if tipo_treino == "Combate":
            aumento = 150
            gasto_energia = 30
        elif tipo_treino == "Meditação":
            aumento = 100
            gasto_energia = 20
        elif tipo_treino == "Carga Energética":
            aumento = 50
            gasto_energia = 15
        else:
            return False
        
        if self.energia >= gasto_energia:
            self.nivel_poder += aumento
            self.energia -= gasto_energia
            self.status = "Treinando"
            return True
        return False
    
    def recuperar_energia(self, quantidade=20):
        """Recupera energia do guerreiro"""
        self.energia = min(self.energia + quantidade, 100)
        if self.energia == 100:
            self.status = "Disponível"
    
    def descansar(self):
        """Guerreiro descansa e recupera toda sua energia"""
        self.energia = 100
        self.status = "Disponível"


def inicializar_guerreiros():
    """
    Cria e retorna a lista inicial de guerreiros Dragon Ball Z
    
    Returns:
        list: Lista com objetos Guerreiro pré-configurados
    """
    guerreiros = [
        Guerreiro("Goku", 9000, 100),
        Guerreiro("Vegeta", 8500, 95),
        Guerreiro("Gohan", 7500, 90),
        Guerreiro("Krillin", 4000, 85),
        Guerreiro("Piccolo", 6500, 88),
        Guerreiro("Trunks", 7000, 92),
        Guerreiro("Goten", 6800, 90),
        Guerreiro("Tien", 4500, 87),
        Guerreiro("Chiaotzu", 3500, 80),
        Guerreiro("Yamcha", 3000, 78),
        Guerreiro("Nappa", 5000, 89),
        Guerreiro("Raditz", 4500, 86),
    ]
    return guerreiros
