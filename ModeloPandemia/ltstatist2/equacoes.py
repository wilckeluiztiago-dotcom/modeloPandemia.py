class LTEquacoes:
    """
    Biblioteca de equações diferenciais para modelos epidemiológicos.
    Autor: Luiz Tiago Wilcke
    """
    
    @staticmethod
    def sir_model(y, t, beta, gamma):
        """
        Modelo SIR (Suscetíveis, Infectados, Recuperados).
        dS/dt = -beta * S * I / N
        dI/dt = beta * S * I / N - gamma * I
        dR/dt = gamma * I
        """
        S, I, R = y
        N = S + I + R
        
        dSdt = -beta * S * I / N
        dIdt = beta * S * I / N - gamma * I
        dRdt = gamma * I
        
        return [dSdt, dIdt, dRdt]

    @staticmethod
    def seir_model(y, t, beta, sigma, gamma):
        """
        Modelo SEIR (Suscetíveis, Expostos, Infectados, Recuperados).
        dS/dt = -beta * S * I / N
        dE/dt = beta * S * I / N - sigma * E
        dI/dt = sigma * E - gamma * I
        dR/dt = gamma * I
        """
        S, E, I, R = y
        N = S + E + I + R
        
        dSdt = -beta * S * I / N
        dEdt = beta * S * I / N - sigma * E
        dIdt = sigma * E - gamma * I
        dRdt = gamma * I
        
        return [dSdt, dEdt, dIdt, dRdt]

    @staticmethod
    def seird_model(y, t, beta, sigma, gamma, mu):
        """
        Modelo SEIRD (Suscetíveis, Expostos, Infectados, Recuperados, Mortos).
        Adiciona taxa de mortalidade (mu).
        """
        S, E, I, R, D = y
        N = S + E + I + R + D
        
        dSdt = -beta * S * I / N
        dEdt = beta * S * I / N - sigma * E
        dIdt = sigma * E - gamma * I - mu * I
        dRdt = gamma * I
        dDdt = mu * I
        
        return [dSdt, dEdt, dIdt, dRdt, dDdt]
