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

st.header("Análise de Anúncios de Veículos")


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
        f"US$ {filtered_data['price'].mean():,.0f}"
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


#Gráfico  de Disperção (Preço x Quilometragem)
st.subheader("📊 Relação entre Preço e Quilometragem")

fig_scatter = px.scatter(
    filtered_data,
    x="odometer",
    y="price",
    color="condition",
    hover_name="model",
    hover_data=["model_year", "days_listed"],
    title="Preço x Quilometragem"
)

st.plotly_chart(
    fig_scatter,
    use_container_width=True,
    key="grafico_scatter" 
)

#Histograma de preços
st.subheader("💲 Distribuição dos preços")

fig_hist = px.histogram(
    filtered_data,
    x="price",
    nbins=30,
    title="Distribuição dos preços dos veículos"
)

st.plotly_chart(
    fig_hist,
    use_container_width=True,
    key="grafico_hist"
 )

#Tabelas de anúncios mais antigos
st.subheader("🚗 Veículos anunciados há mais tempo")

old_ads = filtered_data.sort_values(
    by="days_listed",
    ascending=False
)

st.dataframe(
    old_ads[
        [
            "model",
            "model_year",
            "price",
            "odometer",
            "condition",
            "days_listed"
        ]
    ].head(10),
    use_container_width=True
)


st.subheader("📌 Principais insights")

st.markdown("""
- A maior parte dos veículos anunciados concentra-se em uma faixa intermediária de preço.
- Veículos com menor quilometragem tendem a apresentar preços mais elevados.
- Alguns anúncios permanecem publicados por longos períodos, indicando possível dificuldade de venda.
- Os filtros permitem comparar diferentes perfis de veículos e suas características.
""")


