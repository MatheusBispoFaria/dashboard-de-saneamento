import streamlit as st
import pandas as pd
import plotly.express as px

# Configuração da página
st.set_page_config(page_title="Dashboard SNIS", layout="wide")

# Carregamento dos dados
@st.cache_data
def load_data():
    # Carregando o arquivo exatamente com o nome enviado
    df = pd.read_csv("br_mdr_snis_municipio_agua_esgoto.csv - Copy")
    return df

df = load_data()

# --- SIDEBAR / FILTROS ---
st.sidebar.header("Filtros")

# Filtro de Ano
anos = sorted(df['ano'].unique(), reverse=True)
ano_selecionado = st.sidebar.selectbox("Ano", anos)

# Filtro de UF
ufs = sorted(df['sigla_uf'].unique())
uf_selecionada = st.sidebar.multiselect("Estados (UF)", ufs, default=ufs)

# Aplicação dos filtros
df_filtrado = df[(df['ano'] == ano_selecionado) & (df['sigla_uf'].isin(uf_selecionada))]

# --- LAYOUT PRINCIPAL ---
st.title("📊 Monitoramento SNIS - Água e Esgoto")

# Métricas Rápidas (KPIs)
m1, m2, m3 = st.columns(3)
m1.metric("Pop. Atendida Água (Soma)", f"{df_filtrado['populacao_atendida_agua'].sum():,.0f}".replace(",", "."))
m2.metric("Pop. Atendida Esgoto (Soma)", f"{df_filtrado['populacao_atentida_esgoto'].sum():,.0f}".replace(",", "."))
m3.metric("Municípios Selecionados", len(df_filtrado))

st.divider()

# Colunas de Gráficos
col_esq, col_dir = st.columns(2)

with col_esq:
    st.subheader("Distribuição de Água por UF")
    fig_barra = px.bar(
        df_filtrado.groupby('sigla_uf')['populacao_atendida_agua'].sum().reset_index(),
        x='sigla_uf',
        y='populacao_atendida_agua',
        title="População Atendida com Água por Estado",
        labels={'populacao_atendida_agua': 'População', 'sigla_uf': 'UF'}
    )
    st.plotly_chart(fig_barra, use_container_width=True)

with col_dir:
    st.subheader("Água vs Esgoto por Município")
    fig_scatter = px.scatter(
        df_filtrado,
        x="populacao_atendida_agua",
        y="populacao_atentida_esgoto",
        color="sigla_uf",
        hover_data=["id_municipio"],
        title="Comparativo de Atendimento"
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

# Tabela Padrão
st.subheader("Visualização dos Dados")
st.dataframe(df_filtrado, use_container_width=True)