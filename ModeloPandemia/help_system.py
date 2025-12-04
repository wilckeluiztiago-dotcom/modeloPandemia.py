import tkinter as tk
from tkinter import messagebox

class HelpSystem:
    """
    Sistema de ajuda e documentação interna.
    """
    
    @staticmethod
    def mostrar_ajuda_modelo(modelo):
        textos = {
            "SIR": "O modelo SIR divide a população em três compartimentos:\n"
                   "- Suscetíveis (S): Indivíduos que podem contrair a doença.\n"
                   "- Infectados (I): Indivíduos que têm a doença e podem transmiti-la.\n"
                   "- Recuperados (R): Indivíduos que se recuperaram e têm imunidade.\n\n"
                   "Parâmetros:\n"
                   "- Beta: Taxa de transmissão.\n"
                   "- Gamma: Taxa de recuperação.",
            "SEIR": "O modelo SEIR adiciona o compartimento de Expostos (E),\n"
                    "representando o período de incubação onde o indivíduo foi infectado\n"
                    "mas ainda não é infeccioso.\n\n"
                    "Parâmetros Extras:\n"
                    "- Sigma: Taxa de incubação (1/período de incubação).",
            "SEIRD": "O modelo SEIRD adiciona o compartimento de Mortos (D),\n"
                     "para contabilizar a letalidade da doença.\n\n"
                     "Parâmetros Extras:\n"
                     "- Mu: Taxa de mortalidade."
        }
        texto = textos.get(modelo, "Ajuda não disponível para este modelo.")
        messagebox.showinfo(f"Ajuda: Modelo {modelo}", texto)

    @staticmethod
    def mostrar_sobre():
        from about import About
        About.show()
