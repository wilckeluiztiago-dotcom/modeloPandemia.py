from .estatistica import LTEstatistica

class LTModelosLineares:
    """
    Modelos lineares e regressão.
    Autor: Luiz Tiago Wilcke
    """
    
    @staticmethod
    def regressao_linear_simples(x, y):
        """
        Calcula os coeficientes a e b para y = ax + b
        Retorna (a, b, r_squared)
        """
        if len(x) != len(y):
            raise ValueError("Vetores x e y devem ter o mesmo tamanho")
            
        n = len(x)
        mx = LTEstatistica.media(x)
        my = LTEstatistica.media(y)
        
        numerador = sum((xi - mx) * (yi - my) for xi, yi in zip(x, y))
        denominador = sum((xi - mx) ** 2 for xi in x)
        
        if denominador == 0:
            return 0.0, 0.0, 0.0
            
        a = numerador / denominador
        b = my - a * mx
        
        # Cálculo do R^2
        y_pred = [a * xi + b for xi in x]
        ss_res = sum((yi - ypi) ** 2 for yi, ypi in zip(y, y_pred))
        ss_tot = sum((yi - my) ** 2 for yi in y)
        
        r_squared = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0.0
        
        return a, b, r_squared

    @staticmethod
    def projecao_linear(x_futuro, a, b):
        return [a * xi + b for xi in x_futuro]
