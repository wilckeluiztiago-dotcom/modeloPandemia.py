from ltstatist2.estatistica import LTEstatistica
from ltstatist2.modelos_lineares import LTModelosLineares

class AnalysisTools:
    """
    Ferramentas de análise integradas.
    """
    
    @staticmethod
    def comparar_curvas(curva1, curva2):
        """
        Calcula correlação e erro médio quadrático entre duas curvas.
        """
        if len(curva1) != len(curva2):
            # Ajustar tamanhos se necessário (simplificação: cortar no menor)
            n = min(len(curva1), len(curva2))
            c1 = curva1[:n]
            c2 = curva2[:n]
        else:
            c1 = curva1
            c2 = curva2
            
        corr = LTEstatistica.correlacao_pearson(c1, c2)
        mse = sum((a - b)**2 for a, b in zip(c1, c2)) / len(c1)
        
        return {
            "correlacao": corr,
            "mse": mse
        }

    @staticmethod
    def projetar_tendencia(dados_historicos, dias_futuros):
        """
        Faz uma projeção linear simples baseada nos últimos dados.
        """
        n = len(dados_historicos)
        x = list(range(n))
        a, b, r2 = LTModelosLineares.regressao_linear_simples(x, dados_historicos)
        
        x_futuro = list(range(n, n + dias_futuros))
        projecao = LTModelosLineares.projecao_linear(x_futuro, a, b)
        
        return projecao, r2
