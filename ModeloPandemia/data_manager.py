import json
import os
from config import DATA_DIR

class DataManager:
    """
    Gerenciamento de dados (salvar/carregar cenários).
    """
    
    def __init__(self):
        if not os.path.exists(DATA_DIR):
            os.makedirs(DATA_DIR)
            
    def salvar_cenario(self, nome_arquivo, dados):
        caminho = os.path.join(DATA_DIR, nome_arquivo)
        with open(caminho, 'w') as f:
            json.dump(dados, f, indent=4)
            
    def carregar_cenario(self, nome_arquivo):
        caminho = os.path.join(DATA_DIR, nome_arquivo)
        if not os.path.exists(caminho):
            return None
        with open(caminho, 'r') as f:
            return json.load(f)
            
    def listar_cenarios(self):
        return [f for f in os.listdir(DATA_DIR) if f.endswith('.json')]
