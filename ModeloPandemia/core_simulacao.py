import numpy as np
from ltstatist2.solver import LTSolver
from core_pandemia import CorePandemia

class CoreSimulacao:
    """
    Motor de simulação que coordena a execução dos modelos.
    """
    
    def __init__(self):
        self.core_pandemia = CorePandemia()
        self.solver = LTSolver()
        
    def executar_simulacao(self, modelo_nome, y0, t_max, passos, params):
        """
        Executa a simulação do modelo escolhido.
        
        :param modelo_nome: Nome do modelo (SIR, SEIR, etc.)
        :param y0: Condições iniciais
        :param t_max: Tempo máximo da simulação
        :param passos: Número de passos de tempo
        :param params: Lista de parâmetros do modelo (beta, gamma, etc.)
        :return: (t, resultados)
        """
        func_modelo = self.core_pandemia.get_modelo(modelo_nome)
        if not func_modelo:
            raise ValueError(f"Modelo {modelo_nome} não encontrado.")
            
        t = np.linspace(0, t_max, passos)
        
        # Usando Runge-Kutta 4 da nossa biblioteca LTStatist2
        resultados = self.solver.runge_kutta_4(func_modelo, y0, t, args=tuple(params))
        
        return t, resultados
