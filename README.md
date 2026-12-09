
# ⛽ Previsão de Consumo de Combustível

Projeto de análise de dados e Machine Learning desenvolvido para estimar a eficiência de consumo de combustível (km/l) com base na distância percorrida.

O projeto utiliza dados reais de abastecimento do meu próprio veículo, aplicando conceitos de processamento de dados, análise exploratória, regressão linear e desenvolvimento de dashboards interativos.

## 🎯 Objetivos

- Aplicar técnicas de limpeza e transformação de dados.
- Explorar a relação entre distância percorrida e eficiência de combustível.
- Implementar um modelo de Regressão Linear.
- Desenvolver uma interface interativa para visualização de dados e previsões.
- Consolidar conhecimentos em Python, Engenharia de Dados e Machine Learning.

## 📊 Dashboard Interativo

O dashboard foi desenvolvido com Streamlit e permite:

- Simular uma distância a ser percorrida.
- Visualizar a estimativa de rendimento em km/l.
- Analisar os dados históricos de abastecimento.
- Visualizar a linha de tendência do modelo de Regressão Linear.

![Dashboard](reports/figures/print_dashboard.png)

## 📈 Análise de Dados

Gráfico de dispersão com os dados reais de abastecimento e a linha de tendência gerada pelo modelo de Regressão Linear.

![Gráfico de Regressão Linear](reports/figures/grafico_ia_tecnico.png)

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem de programação |
| Pandas | Manipulação e tratamento de dados |
| NumPy | Operações numéricas |
| Scikit-learn | Treinamento e previsão do modelo |
| Matplotlib | Visualização de dados |
| Plotly | Gráficos interativos |
| Streamlit | Desenvolvimento do dashboard |
| Poetry | Gerenciamento de dependências |
| Git e GitHub | Controle de versão |

## 🔄 Etapas do Projeto

### 1. Extração dos dados

Carregamento dos registros de abastecimento armazenados em um arquivo CSV.

### 2. Tratamento e transformação

- Remoção de colunas desnecessárias.
- Conversão de valores para formatos numéricos.
- Padronização dos formatos de datas.
- Tratamento de valores ausentes.
- Filtragem de valores fora do intervalo de eficiência definido.
- Agrupamento dos registros por data.
- Recálculo da eficiência de combustível (km/l).

### 3. Treinamento do modelo

Implementação de um modelo de Regressão Linear utilizando a biblioteca Scikit-learn.

- Variável independente (X): distância percorrida em quilômetros.
- Variável dependente (y): eficiência de combustível em km/l.
- Algoritmo: Linear Regression.

### 4. Visualização dos resultados

Apresentação dos dados históricos e das estimativas do modelo por meio de gráficos e de um dashboard interativo.

## 📁 Estrutura do Projeto

```text
projeto-combustivel/
├── app/
│   └── app.py
├── data/
│   └── raw/
│       └── carro_combustivel.csv
├── src/
│   └── treinamento.py
├── reports/
│   └── figures/
│       ├── grafico_ia_tecnico.png
│       └── print_dashboard.png
├── README.md
├── poetry.lock
└── pyproject.toml
```

## ⚙️ Como Executar o Projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/elias-ml-dev/projeto-combustivel.git
cd projeto-combustivel
```

### 2. Instalar as dependências

```bash
poetry install
```

### 3. Executar o treinamento

```bash
poetry run python src/treinamento.py
```

### 4. Executar o dashboard

```bash
poetry run streamlit run app/app.py
```

## ⚠️ Limitações do Modelo

Atualmente, o modelo utiliza apenas a distância percorrida como variável de entrada.

Entretanto, a eficiência de combustível pode ser influenciada por outros fatores, como:

- Condições de trânsito.
- Velocidade média.
- Estilo de condução.
- Condições mecânicas do veículo.
- Utilização do ar-condicionado.

As previsões possuem caráter experimental e educacional. O desempenho do modelo ainda precisa ser avaliado por meio de métricas e dados de teste.

## 📌 Próximas Melhorias

- [x] Coleta de dados reais.
- [x] Limpeza e transformação dos dados.
- [x] Implementação da Regressão Linear.
- [x] Desenvolvimento do dashboard interativo.
- [x] Organização da estrutura do repositório.
- [ ] Modularização do código.
- [ ] Separação dos dados de treinamento e teste.
- [ ] Implementação das métricas MAE, RMSE e R².
- [ ] Exploração de novas variáveis.
- [ ] Comparação com outros modelos de regressão.
- [ ] Publicação do dashboard online.

## 📚 Sobre o Projeto

Este projeto faz parte da minha jornada de aprendizado em Inteligência Artificial, Machine Learning e Engenharia de Dados, com foco na aplicação prática dos conhecimentos adquiridos durante minha formação.

## 👨‍💻 Autor

**Elias Santos Silva**

Graduando em Inteligência Artificial e Machine Learning  
Estudante de Técnico em Desenvolvimento de Sistemas

- [LinkedIn](https://linkedin.com/in/elias-santos-dev)
- [GitHub](https://github.com/elias-ml-dev)
