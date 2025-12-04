import math

class LTSolver:
    """
    Módulo de resolução numérica de alta precisão para equações diferenciais.
    Autor: Luiz Tiago Wilcke
    """
    
    @staticmethod
    def runge_kutta_4(f, y0, t, args=()):
        """
        Método de Runge-Kutta de 4ª ordem para resolver sistemas de EDOs.
        
        :param f: Função que define o sistema de equações dy/dt = f(y, t, *args)
        :param y0: Condições iniciais (lista ou array)
        :param t: Array de pontos no tempo
        :param args: Argumentos extras para a função f
        :return: Lista de soluções para cada passo de tempo
        """
        n = len(t)
        y = [y0]
        
        for i in range(n - 1):
            h = t[i+1] - t[i]
            yi = y[-1]
            ti = t[i]
            
            k1 = f(yi, ti, *args)
            
            y_k2 = [yi[j] + 0.5 * h * k1[j] for j in range(len(yi))]
            k2 = f(y_k2, ti + 0.5 * h, *args)
            
            y_k3 = [yi[j] + 0.5 * h * k2[j] for j in range(len(yi))]
            k3 = f(y_k3, ti + 0.5 * h, *args)
            
            y_k4 = [yi[j] + h * k3[j] for j in range(len(yi))]
            k4 = f(y_k4, ti + h, *args)
            
            y_next = [yi[j] + (h / 6.0) * (k1[j] + 2*k2[j] + 2*k3[j] + k4[j]) for j in range(len(yi))]
            y.append(y_next)
            
        return y

    @staticmethod
    def euler_melhorado(f, y0, t, args=()):
        """
        Método de Euler Melhorado (Heun) para resolver sistemas de EDOs.
        """
        n = len(t)
        y = [y0]
        
        for i in range(n - 1):
            h = t[i+1] - t[i]
            yi = y[-1]
            ti = t[i]
            
            k1 = f(yi, ti, *args)
            
            y_temp = [yi[j] + h * k1[j] for j in range(len(yi))]
            k2 = f(y_temp, ti + h, *args)
            
            y_next = [yi[j] + (h / 2.0) * (k1[j] + k2[j]) for j in range(len(yi))]
            y.append(y_next)
            
        return y
