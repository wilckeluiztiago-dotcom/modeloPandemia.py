import tkinter as tk
from tkinter import ttk

class InputPanel(ttk.Frame):
    """
    Painel de entrada de variáveis.
    """
    
    def __init__(self, parent, callback_simular):
        super().__init__(parent)
        self.callback_simular = callback_simular
        self.entries = {}
        self.vars = {}
        
        self.create_widgets()
        
    def create_widgets(self):
        # Seleção de Modelo
        lbl_modelo = ttk.Label(self, text="Modelo:")
        lbl_modelo.grid(row=0, column=0, padx=5, pady=5, sticky='e')
        
        self.combo_modelo = ttk.Combobox(self, values=["SIR", "SEIR", "SEIRD"])
        self.combo_modelo.current(0)
        self.combo_modelo.grid(row=0, column=1, padx=5, pady=5)
        self.combo_modelo.bind("<<ComboboxSelected>>", self.on_model_change)
        
        # Container para parâmetros dinâmicos
        self.param_frame = ttk.LabelFrame(self, text="Parâmetros")
        self.param_frame.grid(row=1, column=0, columnspan=2, padx=5, pady=5, sticky='ew')
        
        # Botão Simular
        btn_simular = ttk.Button(self, text="Simular", command=self.on_simular)
        btn_simular.grid(row=2, column=0, columnspan=2, pady=10)
        
        self.update_inputs("SIR")
        
    def on_model_change(self, event):
        modelo = self.combo_modelo.get()
        self.update_inputs(modelo)
        
    def update_inputs(self, modelo):
        # Limpar widgets anteriores
        for widget in self.param_frame.winfo_children():
            widget.destroy()
        self.entries = {}
        
        # Parâmetros comuns
        params = [
            ("População Total (N)", "1000000"),
            ("Tempo Máximo (dias)", "100"),
            ("Infectados Iniciais (I0)", "1"),
            ("Beta (Transmissão)", "0.3"),
            ("Gamma (Recuperação)", "0.1")
        ]
        
        if modelo in ["SEIR", "SEIRD"]:
            params.append(("Sigma (Incubação)", "0.2"))
            
        if modelo == "SEIRD":
            params.append(("Mu (Mortalidade)", "0.01"))
            
        for i, (label_text, default) in enumerate(params):
            lbl = ttk.Label(self.param_frame, text=label_text)
            lbl.grid(row=i, column=0, padx=5, pady=2, sticky='e')
            
            ent = ttk.Entry(self.param_frame)
            ent.insert(0, default)
            ent.grid(row=i, column=1, padx=5, pady=2)
            
            # Mapear nome da variável para o entry
            key = label_text.split("(")[0].strip() # Simplificação
            if "Beta" in label_text: key = "beta"
            elif "Gamma" in label_text: key = "gamma"
            elif "Sigma" in label_text: key = "sigma"
            elif "Mu" in label_text: key = "mu"
            elif "População" in label_text: key = "N"
            elif "Tempo" in label_text: key = "t_max"
            elif "Infectados" in label_text: key = "I0"
            
            self.entries[key] = ent
            
    def on_simular(self):
        try:
            dados = {k: float(v.get()) for k, v in self.entries.items()}
            modelo = self.combo_modelo.get()
            self.callback_simular(modelo, dados)
        except ValueError:
            tk.messagebox.showerror("Erro", "Por favor, insira valores numéricos válidos.")

    def get_modelo_selecionado(self):
        return self.combo_modelo.get()
