import math

class LTEstatistica:
    """
    Ferramentas estatísticas avançadas.
    Autor: Luiz Tiago Wilcke
    """
    
    @staticmethod
    def media(dados):
        if not dados: return 0.0
        return sum(dados) / len(dados)
    
    @staticmethod
    def variancia(dados, amostral=True):
        if len(dados) < 2: return 0.0
        m = LTEstatistica.media(dados)
        soma_quadrados = sum((x - m) ** 2 for x in dados)
        divisor = len(dados) - 1 if amostral else len(dados)
        return soma_quadrados / divisor
    
    @staticmethod
    def desvio_padrao(dados, amostral=True):
        return math.sqrt(LTEstatistica.variancia(dados, amostral))
    
    @staticmethod
    def covariancia(x, y, amostral=True):
        if len(x) != len(y) or len(x) < 2: return 0.0
        mx = LTEstatistica.media(x)
        my = LTEstatistica.media(y)
        soma_produto = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y))
        divisor = len(x) - 1 if amostral else len(x)
        return soma_produto / divisor

    @staticmethod
    def correlacao_pearson(x, y):
        cov = LTEstatistica.covariancia(x, y)
        sx = LTEstatistica.desvio_padrao(x)
        sy = LTEstatistica.desvio_padrao(y)
        if sx == 0 or sy == 0: return 0.0
        return cov / (sx * sy)
