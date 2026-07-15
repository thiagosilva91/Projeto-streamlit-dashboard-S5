#Importar bibliotecas

import pandas as pd
import plotly.express as px
import streamlit as st

#Ler os dados
car_data = pd.read_csv("vehicles.csv")

#Título e  Cabeçalho
st.title ("🚗 Dashboard de Análise de Veículos Usados")

st.markdown("""
 Este dashboard permite explorar informações sobre veículos usados, incluindo preços, quilometragem e características dos anúncios.

**Tecnologias utilizadas**
- Python
- Pandas
- Streamlit
- Plotly
""")

st.divider()


#KPIs médias total
total_veiculos = len(car_data)

preco_medio = car_data["price"].mean()

km_medio = car_data["odometer"].mean()

dias_anunciados = car_data["days_listed"].mean()

col1, col2 = st.columns(2)

with col1:
    st.metric("🚗 Total de anúncios", f"{total_veiculos:,}")

with col2:
    st.metric("💰 Preço médio", f"US$ {preco_medio:,.0f}")

col3, col4 = st.columns(2)
with col3:
        st.metric("🛣️ Quilometragem média", f"{km_medio:,.0f}")

with col4:
        st.metric("📅 Média de dias anunciados", f"{dias_anunciados:.0f}")

st.divider()



#Filtros para KPIs
st.sidebar.header("Filtros")

#Filtro tipo
vehicle_type = st.sidebar.multiselect(
    "Tipo de Veículo:",
    options=car_data['type'].unique(),
    default=car_data['type'].unique()
)

#Filtro condição
condition = st.sidebar.multiselect(
    "Condição:",
    options=car_data['condition'].unique(),
    default=car_data['condition'].unique()
)

#Filtro dias anunciados
days_range = st.sidebar.slider(
    "Dias anunciados:",
    int(car_data['days_listed'].min()),
    int(car_data['days_listed'].max()),
    (
        int(car_data['days_listed'].min()),
        int(car_data['days_listed'].max())
    )
)


#Aplicar filtros
filtered_data = car_data[
    (car_data['type'].isin(vehicle_type)) &
    (car_data['condition'].isin(condition)) &
    (car_data['days_listed'] >= days_range[0]) &
    (car_data['days_listed'] <= days_range[1])
]


#KPIs filtrados
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Quantidade de anúncios",
        filtered_data.shape[0]
    )

with col2:
    st.metric(
        "Preço médio",
        f"$ {filtered_data['price'].mean():,.0f}"
    )

with col3:
    st.metric(
        "Quilometragem média",
        f"{filtered_data['odometer'].mean():,.0f}"
    )


#Segunda linha de KPIs
col4, col5, col6 = st.columns(3)

with col4:
    st.metric(
        "Média dias anunciados",
        f"{filtered_data['days_listed'].mean():.0f} dias"
    )

with col5:
    st.metric(
        "Maior tempo anunciado",
        f"{filtered_data['days_listed'].max():.0f} dias"
    )

with col6:
    st.metric(
        "Anúncios +90 dias",
        filtered_data[
            filtered_data['days_listed'] > 90
        ].shape[0]
    )


st.header("Análise de Anúncios de Veículos")

#Descrição
st.write("Este aplicativo permite visualizar informações do conjunto de dados de anúncios de veículos.")

#Botão para criar histograma
hist_button = st.button("Criar Histograma")
if hist_button:
    st.write("Histograma da quilometragem dos veículos")
    fig = px.histogram(
        car_data,
        x="odometer",
        title="Distribuição da Quilometragem"
    )
    st.plotly_chart(fig, use_container_width=True)

#Botão para criar gráfico de  dispersão
scatter_button = st.button ("Criar Gráfico de Dispersão")

if scatter_button:
    st.write("Gráfico de dispersão entre preço e quilometragem")
    fig = px.scatter(
        car_data,
        x="odometer",
        y="price",
        title="Preço x Quilometragem"
    )
    st.plotly_chart(fig, use_container_width=True)

