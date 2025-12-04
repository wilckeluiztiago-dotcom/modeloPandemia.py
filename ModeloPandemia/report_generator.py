import os
from config import REPORTS_DIR
from utils_format import format_float

class ReportGenerator:
    """
    Gerador de relatórios numéricos.
    """
    
    def __init__(self):
        if not os.path.exists(REPORTS_DIR):
            os.makedirs(REPORTS_DIR)
            
    def gerar_relatorio_csv(self, nome_arquivo, t, resultados, colunas):
        caminho = os.path.join(REPORTS_DIR, nome_arquivo)
        with open(caminho, 'w') as f:
            # Cabeçalho
            header = "Tempo," + ",".join(colunas) + "\n"
            f.write(header)
            
            # Dados
            for i in range(len(t)):
                linha_tempo = format_float(t[i])
                linha_dados = ",".join([format_float(val) for val in resultados[i]])
                f.write(f"{linha_tempo},{linha_dados}\n")
                
    def gerar_resumo_texto(self, nome_arquivo, modelo, params, picos):
        caminho = os.path.join(REPORTS_DIR, nome_arquivo)
        with open(caminho, 'w') as f:
            f.write(f"Relatório de Simulação - Modelo {modelo}\n")
            f.write("="*40 + "\n\n")
            f.write("Parâmetros:\n")
            for k, v in params.items():
                f.write(f"{k}: {format_float(v)}\n")
            f.write("\nResultados Principais:\n")
            for k, v in picos.items():
                f.write(f"Pico de {k}: {format_float(v)}\n")
