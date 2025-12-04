import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from config import PLOT_FIGSIZE, PLOT_DPI

class PlotManager:
    """
    Gerencia os gráficos da simulação.
    """
    
    def __init__(self, parent):
        self.figure = plt.figure(figsize=PLOT_FIGSIZE, dpi=PLOT_DPI)
        self.ax = self.figure.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.figure, master=parent)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
    def plotar_resultados(self, t, resultados, labels):
        self.ax.clear()
        
        # Resultados é uma lista de listas (passos x variáveis)
        # Precisamos transpor para plotar
        variaveis = list(zip(*resultados))
        
        for i, var in enumerate(variaveis):
            if i < len(labels):
                self.ax.plot(t, var, label=labels[i])
                
        self.ax.set_title("Evolução da Pandemia")
        self.ax.set_xlabel("Tempo (dias)")
        self.ax.set_ylabel("População")
        self.ax.legend()
        self.ax.grid(True)
        self.canvas.draw()
