import math

def calcular_R0(beta, gamma):
    """
    Calcula o número básico de reprodução (R0).
    R0 = beta / gamma
    """
    if gamma == 0:
        return float('inf')
    return beta / gamma

def calcular_pico_infectados(S0, I0, R0_val):
    """
    Estima o pico de infectados (aproximação para SIR).
    I_max = N - (N/R0) * (1 + ln(R0))  (aproximado, assumindo S0 ~ N)
    """
    # Esta é uma fórmula analítica aproximada, válida quando S0 é próximo de N
    # I_max = 1 - (1/R0) * (1 + ln(R0*S0))  (normalizado)
    # Aqui retornamos None pois é melhor simular para ter precisão
    return None 

def interpolar(x, x_vals, y_vals):
    """
    Interpolação linear simples.
    """
    # Implementação básica se necessário
    pass
