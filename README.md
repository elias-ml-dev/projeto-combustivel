
# ⛽ Previsão de Consumo de Combustível

Projeto de análise de dados e Machine Learning desenvolvido para estimar a eficiência de combustível (km/l) com base na distância percorrida, utilizando dados reais de abastecimento do meu próprio veículo.

O objetivo é aplicar conhecimentos de tratamento de dados, Regressão Linear e desenvolvimento de aplicações interativas.

## 🖥️ Dashboard Online

A aplicação permite simular distâncias, visualizar estimativas de rendimento e analisar o histórico de abastecimentos.

**[Acessar dashboard interativo](https://projeto-combustivel.streamlit.app/)**

![Dashboard](reports/figures/print_dashboard.png)

## 🛠️ Tecnologias Utilizadas

- Python
- Pandas e NumPy
- Scikit-learn
- Matplotlib e Plotly
- Streamlit
- Poetry
- Git e GitHub

## 🔄 Etapas do Projeto

- Extração dos dados de um arquivo CSV.
- Limpeza e transformação dos dados.
- Padronização de datas e valores numéricos.
- Agrupamento dos registros por data.
- Treinamento do modelo de Regressão Linear.
- Desenvolvimento do dashboard interativo.
- Deploy no Streamlit Community Cloud.

## 📈 Modelo de Machine Learning

O modelo utiliza Regressão Linear para estimar a eficiência de combustível.

- **Variável independente (X):** distância percorrida (km).
- **Variável dependente (y):** eficiência de combustível (km/l).

![Regressão Linear](reports/figures/grafico_ia_tecnico.png)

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
├── poetry.lock
├── pyproject.toml
├── requirements.txt
└── README.md
```

## ⚙️ Execução Local

Requisitos: Python 3.13+ e Poetry.

```bash
git clone https://github.com/elias-ml-dev/projeto-combustivel.git
cd projeto-combustivel
poetry install --no-root
poetry run streamlit run app/app.py
```

## 🚧 Limitações e Próximas Melhorias

O modelo possui caráter experimental e educacional, utilizando apenas a distância percorrida como variável de entrada. Seu desempenho ainda não foi avaliado com dados de teste.

- [ ] Modularizar o código.
- [ ] Separar os dados de treinamento e teste.
- [ ] Implementar métricas de avaliação (MAE, RMSE e R²).
- [ ] Explorar novas variáveis.
- [ ] Comparar diferentes modelos de regressão.

## 📚 Referência

Este projeto teve como referência o `projeto-ml-pizzas`, utilizado como base de estudo para compreender a aplicação da Regressão Linear.

A partir dessa referência, adaptei os conceitos aprendidos para um problema do meu cotidiano, utilizando dados reais de abastecimento.

## 👨‍💻 Autor

**Elias Santos Silva**

Graduando em Inteligência Artificial e Machine Learning | Estudante de Técnico em Desenvolvimento de Sistemas.

[LinkedIn](https://linkedin.com/in/elias-santos-dev) | [GitHub](https://github.com/elias-ml-dev)
