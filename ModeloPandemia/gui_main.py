import tkinter as tk
from tkinter import ttk
from config import *
from gui_inputs import InputPanel
from gui_plots import PlotManager
from gui_render import EquationRenderer
from core_simulacao import CoreSimulacao
from core_pandemia import CorePandemia
from report_generator import ReportGenerator
from help_system import HelpSystem

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(f"{APP_NAME} - v{APP_VERSION}")
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.configure(bg=THEME_COLOR)
        
        self.core_simulacao = CoreSimulacao()
        self.core_pandemia = CorePandemia()
        self.report_gen = ReportGenerator()
        
        self.setup_ui()
        
    def setup_ui(self):
        # Estilo
        style = ttk.Style()
        style.theme_use('clam')
        
        # Menu
        menubar = tk.Menu(self)
        self.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Arquivo", menu=file_menu)
        file_menu.add_command(label="Sair", command=self.quit)
        
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Ajuda", menu=help_menu)
        help_menu.add_command(label="Sobre", command=HelpSystem.mostrar_sobre)
        
        # Layout Principal
        main_frame = ttk.Frame(self)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Esquerda: Inputs e Equações
        left_panel = ttk.Frame(main_frame, width=300)
        left_panel.pack(side='left', fill='y', padx=5)
        
        self.inputs = InputPanel(left_panel, self.executar_simulacao)
        self.inputs.pack(fill='x', pady=5)
        
        self.renderer = EquationRenderer(left_panel)
        # Renderiza equação inicial
        self.renderer.render(self.renderer.get_equacao_latex("SIR"))
        
        # Direita: Gráficos e Resultados
        right_panel = ttk.Frame(main_frame)
        right_panel.pack(side='right', fill='both', expand=True, padx=5)
        
        self.plot_manager = PlotManager(right_panel)
        
        # Área de texto para resultados numéricos
        self.txt_resultados = tk.Text(right_panel, height=10)
        self.txt_resultados.pack(fill='x', pady=5)
        
    def executar_simulacao(self, modelo, dados):
        # Atualizar equação
        self.renderer.render(self.renderer.get_equacao_latex(modelo))
        
        # Preparar parâmetros
        N = dados['N']
        I0 = dados['I0']
        t_max = dados['t_max']
        
        # Definir condições iniciais
        # Assumindo R0 = 0, E0 = 0, D0 = 0
        if modelo == "SIR":
            S0 = N - I0
            y0 = [S0, I0, 0]
            params = [dados['beta'], dados['gamma']]
        elif modelo == "SEIR":
            S0 = N - I0 # Simplificação: E0=0
            y0 = [S0, 0, I0, 0]
            params = [dados['beta'], dados['sigma'], dados['gamma']]
        elif modelo == "SEIRD":
            S0 = N - I0
            y0 = [S0, 0, I0, 0, 0]
            params = [dados['beta'], dados['sigma'], dados['gamma'], dados['mu']]
            
        # Executar simulação
        t, resultados = self.core_simulacao.executar_simulacao(modelo, y0, t_max, 1000, params)
        
        # Plotar
        labels = self.core_pandemia.get_variaveis_estado(modelo)
        self.plot_manager.plotar_resultados(t, resultados, labels)
        
        # Mostrar resultados numéricos (último passo)
        self.mostrar_resultados_texto(t, resultados, labels)
        
        # Gerar relatório CSV
        self.report_gen.gerar_relatorio_csv("ultimo_resultado.csv", t, resultados, labels)
        
    def mostrar_resultados_texto(self, t, resultados, labels):
        self.txt_resultados.delete(1.0, tk.END)
        self.txt_resultados.insert(tk.END, "Resultados Finais (8 dígitos de precisão):\n")
        
        ultimo_res = resultados[-1]
        for i, label in enumerate(labels):
            val = ultimo_res[i]
            self.txt_resultados.insert(tk.END, f"{label}: {val:.8f}\n")

if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()
