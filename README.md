# Sprint 5 - Dashboard de Análise de Anúncios de Veículos

## Descrição

Este projeto foi desenvolvido como parte da Sprint 5 do curso de Ciência de Dados.

A aplicação foi construída utilizando Streamlit e permite analisar um conjunto de dados de anúncios de veículos por meio de filtros interativos, indicadores de desempenho (KPIs) e visualizações gráficas.

O objetivo é facilitar a exploração dos dados e identificar padrões relacionados ao preço, quilometragem, condição do veículo e tempo de anúncio.

## Funcionalidades

    Filtros por:

  - Tipo de veículo
  - Condição do veículo
  - Dias anunciados

    KPIs dinâmicos:

  - Quantidade de anúncios
  - Preço médio
  - Quilometragem média
  - Média de dias anunciados
  - Maior tempo anunciado
  - Quantidade de anúncios com mais de 90 dias

    Visualizações:

  - Gráfico de dispersão entre preço e quilometragem
  - Histograma da distribuição dos preços
  - Tabela com os veículos anunciados há mais tempo

## Tecnologias utilizadas

    Python
    Pandas
    Plotly
    Streamlit


## Estrutura do projeto


Sprint_5/
│
├── app.py
├── requirements.txt
├── vehicles.csv
├── README.md
└── notebooks/
    └── EDA.ipynb


## Como executar o projeto

Clone o repositório:

bash
git clone <https://github.com/thiagosilva91/Projeto-streamlit-dashboard-S5.git>


Instale as dependências:

bash
pip install -r requirements.txt


Execute a aplicação:

bash
streamlit run app.py


## Aplicação online

Link do Render:

     https://projeto-streamlit-dashboard-s5.onrender.com 


## Autor

Thiago Silva dos Santos
