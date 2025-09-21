import random

class Personagem:
    def __init__(self, nome, classe, race, forca, des, con, int, sab, car):
        self.nome = nome
        self.classe = classe
        self.race = race
        self.forca = forca 
        self.destreza = des 
        self.constituicao = con
        self.inteligencia = int
        self.sabedoria = sab
        self.carisma = car
        self.mov = None
        self.infra = None
        self.alin = None
        self.habilidade = None
        self.habilidades_classe = None
    
    def printf(self):
        #Mostra todas as informações do personagem
        print("\n" + "═" * 80)
        print(f"FICHA DO PERSONAGEM - {self.nome.upper()}")
        print("═" * 80)
        print(f"Raça: {self.race}")
        print(f"Classe: {self.classe}")
        print(f"Força: {self.forca}")
        print(f"Destreza: {self.destreza}")
        print(f"Constituição: {self.constituicao}")
        print(f"Inteligência: {self.inteligencia}")
        print(f"Sabedoria: {self.sabedoria}")
        print(f"Carisma: {self.carisma}")
        print("═" * 80)

def dado():
    soma = 0
    for i in range(3):
        numero = random.randint(1, 6)
        soma += numero
    return soma

# Adicione esta função para as raças
def obter_racas():
    return [
        {"id": 1, "nome": "Humano", "mov": 9, "infra": 0, "alin": "Neutro", 
         "habilidade": "Aprendizado e Adaptabilidade"},
        {"id": 2, "nome": "Elfo", "mov": 9, "infra": 18, "alin": "Neutro", 
         "habilidade": "Percepção, Graciosos, Arte Marcial do Arco e Imunidades"},
        {"id": 3, "nome": "Anão", "mov": 6, "infra": 18, "alin": "Bondoso", 
         "habilidade": "Mineradores, Vigoroso, Armas Grandes e Inimigos"},
        {"id": 4, "nome": "Halfling", "mov": 6, "infra": 0, "alin": "Neutro", 
         "habilidade": "Furtivos, Destemidos, Bons de Mira, Pequenos e Armas Pequenas/Médias"},
        {"id": 5, "nome": "Gnomo", "mov": 6, "infra": 18, "alin": "Neutro", 
         "habilidade": "Avaliadores, Sagazes, Vigorosos e Restritos"},
        {"id": 6, "nome": "Meio-Elfo", "mov": 9, "infra": 9, "alin": "Maldoso", 
         "habilidade": "Aprendizado, Gracioso, Vigoroso, Idioma extra e Imunidades"}
    ]

# Adicione esta função para as classes
def obter_classes():
    return [
        {"id": 1, "nome": "Guerreiro", 
         "habilidade": "Aparar, Maestria em arma, Ataque Extra, Todas as Armas, Armaduras"},
        {"id": 2, "nome": "Clérigo", 
         "habilidade": "Magias Divinas, Afastar Mortos, Cura, Armas Impactantes, Todas as Armaduras, Todos os Itens Mágicos"},
        {"id": 3, "nome": "Ladrão", 
         "habilidade": "Ataque Furtivo, Ouvir Ruidos, Talentos de Ladrão, Armas Pequenas/Médias, Armaduras Leves"},
        {"id": 4, "nome": "Mago", 
         "habilidade": "Magias Arcanas, Ler Magias, Detectar Magias, Armas Leves, Todos os itens Mágicos"}
    ]