import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import io

class EquationRenderer:
    """
    Renderiza equações LaTeX em um canvas Tkinter.
    """
    
    def __init__(self, parent):
        self.parent = parent
        self.figure = plt.figure(figsize=(5, 1), dpi=100)
        self.ax = self.figure.add_subplot(111)
        self.ax.axis('off')
        self.canvas = FigureCanvasTkAgg(self.figure, master=parent)
        self.canvas.get_tk_widget().pack(fill='x', expand=True)
        
    def render(self, latex_eq):
        self.ax.clear()
        self.ax.axis('off')
        # Renderiza a equação
        self.ax.text(0.5, 0.5, f"${latex_eq}$", fontsize=16, ha='center', va='center')
        self.canvas.draw()

    def get_equacao_latex(self, modelo):
        if modelo == "SIR":
            return r"\frac{dS}{dt} = -\frac{\beta S I}{N}, \quad \frac{dI}{dt} = \frac{\beta S I}{N} - \gamma I, \quad \frac{dR}{dt} = \gamma I"
        elif modelo == "SEIR":
            return r"\frac{dS}{dt} = -\beta \frac{SI}{N}, \frac{dE}{dt} = \beta \frac{SI}{N} - \sigma E, \frac{dI}{dt} = \sigma E - \gamma I, \frac{dR}{dt} = \gamma I"
        elif modelo == "SEIRD":
            return r"SEIRD: \frac{dD}{dt} = \mu I"
        return ""
