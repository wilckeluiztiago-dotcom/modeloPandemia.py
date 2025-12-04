from ltstatist2.equacoes import LTEquacoes

class CorePandemia:
    """
    Classe que encapsula a lógica específica dos modelos de pandemia.
    """
    
    def __init__(self):
        self.modelos = {
            "SIR": LTEquacoes.sir_model,
            "SEIR": LTEquacoes.seir_model,
            "SEIRD": LTEquacoes.seird_model
        }
        
    def get_modelo(self, nome):
        return self.modelos.get(nome)
        
    def get_nomes_modelos(self):
        return list(self.modelos.keys())

    def get_parametros_modelo(self, nome):
        if nome == "SIR":
            return ["beta", "gamma"]
        elif nome == "SEIR":
            return ["beta", "sigma", "gamma"]
        elif nome == "SEIRD":
            return ["beta", "sigma", "gamma", "mu"]
        return []

    def get_variaveis_estado(self, nome):
        if nome == "SIR":
            return ["Suscetíveis", "Infectados", "Recuperados"]
        elif nome == "SEIR":
            return ["Suscetíveis", "Expostos", "Infectados", "Recuperados"]
        elif nome == "SEIRD":
            return ["Suscetíveis", "Expostos", "Infectados", "Recuperados", "Mortos"]
        return []
