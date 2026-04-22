# ⛽ Previsão de Consumo: Dash de Eficiência

Este projeto utiliza **Inteligência Artificial** para prever o rendimento de combustível (km/l) com base na distância percorrida. Diferente de projetos acadêmicos comuns, este modelo foi treinado com **dados reais coletados do meu carro próprio**, refletindo o comportamento de consumo em cenários reais do cotidiano.

## 🖥️ Gráfico de Correlação
![Gráfico de Correlação](grafico_ia_tecnico.png)

## 🚀 Tecnologias Utilizadas
* **Python 3.11+**
* **Poetry** (Gestão profissional de dependências)
* **Scikit-Learn** (Modelo de Regressão Linear)
* **Pandas & NumPy** (Processamento e limpeza de dados)
* **Streamlit** (Interface interativa e Dashboard)
* **Plotly** (Gráficos dinâmicos com tema Dark)

## 🧠 Desafios Técnicos & Engenharia de Dados
Para garantir a precisão da IA com dados de uso real, apliquei as seguintes técnicas:
- **Consolidação de Registros:** Lógica de agrupamento (`groupby`) para tratar múltiplos abastecimentos no mesmo dia, somando litros e distâncias para evitar distorções.
- **Tratamento de Datas Mistas:** Uso de parsing robusto para lidar com diferentes padrões de data no arquivo CSV.
- **Normalização:** Conversão de formatos brasileiros (vírgula para ponto) e remoção de outliers.
- **Análise de Correlação:** Identificação de que o consumo é influenciado por variáveis externas (trânsito, ar-condicionado), explicando a dispersão nos dados.

## 🤔 Diagnóstico da IA (e do meu bolso)
Como os gráficos e a média demonstram, o modelo confirmou cientificamente o que eu já sentia no bolso: meu carro não apenas consome combustível, ele tem um estilo de vida de "open bar". 

A eficiência está tão baixa que a IA quase sugeriu uma intervenção mecânica. O engraçado é que **eu não bebo**, mas o meu carro compensa por nós dois; ele degusta o tanque como se estivesse em um feriado prolongado! ⛽😭

## 🎓 Estado do Projeto & Evolução
Atualmente sou **estudante de Inteligência Artificial e Machine Learning**, e este projeto é um laboratório prático para aplicar conceitos de limpeza de dados e modelos preditivos. O uso da Regressão Linear serve como base para entender a relação entre variáveis, com planos futuros de migrar a análise para **Jupyter Notebooks** e testar modelos mais complexos.

## 📊 Como rodar o projeto
1. Instale as dependências com o Poetry:
   ```bash
   poetry install