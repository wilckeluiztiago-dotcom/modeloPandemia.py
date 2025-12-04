# Modelo de Pandemia LT

**Autor:** Luiz Tiago Wilcke  
**Versão:** 1.0.0

## Descrição

O **Modelo de Pandemia LT** é um software avançado desenvolvido em Python para a simulação e análise de pandemias utilizando modelos compartimentais (SIR, SEIR, SEIRD). O software integra uma biblioteca matemática personalizada de alta precisão, a **LTStatist2**, capaz de resolver sistemas de equações diferenciais e realizar análises estatísticas complexas.

## Funcionalidades Principais

- **Modelos Matemáticos Avançados:** Suporte para modelos SIR, SEIR e SEIRD.
- **Biblioteca LTStatist2:** Biblioteca proprietária para resolução numérica (Runge-Kutta 4ª ordem) e estatística.
- **Alta Precisão:** Resultados numéricos exibidos com 8 dígitos de precisão.
- **Visualização Gráfica:** Gráficos interativos da evolução da pandemia ao longo do tempo.
- **Renderização de Equações:** Exibição das equações diferenciais do modelo selecionado em formato matemático (LaTeX).
- **Relatórios:** Geração automática de relatórios em CSV com os dados da simulação.
- **Interface Gráfica Moderna:** Interface amigável e "bonita" desenvolvida com Tkinter e temas personalizados.

## Estrutura do Projeto (16 Módulos)

O software é composto por 16 módulos principais, além da biblioteca `LTStatist2`:

1.  `main.py`: Ponto de entrada da aplicação.
2.  `config.py`: Configurações globais (cores, fontes, precisão).
3.  `gui_main.py`: Janela principal da interface gráfica.
4.  `gui_inputs.py`: Painel de entrada de parâmetros.
5.  `gui_render.py`: Renderização de equações LaTeX.
6.  `gui_plots.py`: Gerenciamento de gráficos com Matplotlib.
7.  `core_pandemia.py`: Definições dos modelos epidemiológicos.
8.  `core_simulacao.py`: Motor de simulação numérica.
9.  `data_manager.py`: Gerenciamento de arquivos e dados.
10. `report_generator.py`: Geração de relatórios e exportação.
11. `utils_math.py`: Funções matemáticas auxiliares.
12. `utils_format.py`: Formatação de dados (precisão de 8 dígitos).
13. `analysis_tools.py`: Ferramentas de análise estatística e comparativa.
14. `help_system.py`: Sistema de ajuda integrado.
15. `about.py`: Informações sobre o autor e o software.
16. `resources.py`: Gerenciamento de recursos visuais.

### Biblioteca LTStatist2
- `equacoes.py`: Implementação das equações diferenciais.
- `solver.py`: Métodos numéricos (Runge-Kutta, Euler).
- `estatistica.py`: Funções estatísticas (média, variância, covariância).
- `modelos_lineares.py`: Regressão linear e projeções.

## Instalação e Execução

### Pré-requisitos
- Python 3.8 ou superior
- Bibliotecas Python: `numpy`, `matplotlib`, `tkinter` (geralmente vem com Python)

### Instalação das Dependências
```bash
pip install numpy matplotlib
```

### Executando o Software
Navegue até o diretório do projeto e execute o arquivo `main.py`:

```bash
cd "/home/luiztiagowilcke188/Área de trabalho/Projetos/ModeloPandemia"
python main.py
```

## Uso

1.  **Selecione o Modelo:** Escolha entre SIR, SEIR ou SEIRD no menu suspenso.
2.  **Configure os Parâmetros:** Ajuste os valores de população, taxas de transmissão (Beta), recuperação (Gamma), etc.
3.  **Simule:** Clique no botão "Simular".
4.  **Analise:** Visualize o gráfico gerado e os resultados numéricos detalhados na lateral direita.
5.  **Relatórios:** Um arquivo CSV com os resultados da última simulação é gerado automaticamente na pasta `reports`.

## Licença

Este software é de propriedade de **Luiz Tiago Wilcke**. Todos os direitos reservados.
