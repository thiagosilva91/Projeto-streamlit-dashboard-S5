import pandas as pd
import plotly.express as px
import streamlit as st

#Ler os dados
car_data = pd.read_csv("vehicles.csv")

# Cabeçalho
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

#KPIs
total_veiculos = len(car_data)

preco_medio = car_data["price"].mean()

km_medio = car_data["odometer"].mean()

dias_anunciados = car_data["days_listed"].mean()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("🚗 Total de anúncios", f"{total_veiculos:,}")

with col2:
    st.metric("💰 Preço médio", f"US$ {preco_medio:,.0f}")

with col3:
        st.metric("🛣️ Quilometragem média", f"{km_medio:,.0f}")

with col4:
        st.metric("📅 Média de dias anunciados", f"{dias_anunciados:.0f}")

st.divider()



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

