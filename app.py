import streamlit as st
import pandas as pd
import numpy as np

# =========================
# CONFIG UI
# =========================
st.set_page_config(page_title="That Smell Imports - Notebooks AI", layout="wide")

st.title("💻 Recomendação Inteligente de Notebooks")
st.markdown("Descubra o notebook perfeito baseado no seu perfil")

# =========================
# BASE DE DADOS (EXPANSÍVEL)
# =========================
@st.cache_data
def carregar_dados():
    data = [
        {"nome": "Dell Inspiron 15", "preco": 3500, "ram": 8, "ssd": 256, "gpu": 0, "peso": 1.8, "uso": "estudo"},
        {"nome": "Acer Nitro 5", "preco": 5500, "ram": 16, "ssd": 512, "gpu": 1, "peso": 2.5, "uso": "gamer"},
        {"nome": "MacBook Air M1", "preco": 7000, "ram": 8, "ssd": 256, "gpu": 0, "peso": 1.3, "uso": "trabalho"},
        {"nome": "Lenovo IdeaPad 3", "preco": 2800, "ram": 8, "ssd": 256, "gpu": 0, "peso": 1.7, "uso": "estudo"},
        {"nome": "Asus ROG Strix", "preco": 9000, "ram": 32, "ssd": 1024, "gpu": 1, "peso": 2.7, "uso": "gamer"},
        {"nome": "Samsung Book", "preco": 3000, "ram": 8, "ssd": 256, "gpu": 0, "peso": 1.6, "uso": "trabalho"},
        {"nome": "Dell XPS 13", "preco": 8500, "ram": 16, "ssd": 512, "gpu": 0, "peso": 1.2, "uso": "trabalho"},
        {"nome": "Lenovo Legion 5", "preco": 7500, "ram": 16, "ssd": 512, "gpu": 1, "peso": 2.4, "uso": "gamer"},
    ]
    return pd.DataFrame(data)

df = carregar_dados()

# =========================
# SIDEBAR (PERFIL DO USUÁRIO)
# =========================
st.sidebar.header("⚙️ Seu Perfil")

orcamento = st.sidebar.slider("Orçamento (R$)", 2000, 15000, 5000)
uso = st.sidebar.selectbox("Uso principal", ["estudo", "trabalho", "gamer"])
preferencia = st.sidebar.selectbox("Preferência", ["equilibrado", "leve", "potente", "custo-beneficio"])

# =========================
# ENGINE DE RECOMENDAÇÃO
# =========================
def calcular_score(row, perfil):
    score = 0

    # 💰 Orçamento
    if row["preco"] <= perfil["orcamento"]:
        score += 5
    else:
        score -= 3

    # 🎯 Uso
    if row["uso"] == perfil["uso"]:
        score += 6

    # 🎮 GPU
    if perfil["uso"] == "gamer" and row["gpu"] == 1:
        score += 5

    # ⚡ Performance
    score += row["ram"] * 0.3
    score += row["ssd"] / 512

    # 🎒 Leveza
    if perfil["preferencia"] == "leve":
        score += (2.5 - row["peso"]) * 2

    # 💪 Potência
    if perfil["preferencia"] == "potente":
        score += row["ram"] * 0.5 + (row["gpu"] * 5)

    # 💸 Custo-benefício
    if perfil["preferencia"] == "custo-beneficio":
        score += (row["ram"] + row["ssd"]/256) / row["preco"] * 10000

    return score


perfil = {
    "orcamento": orcamento,
    "uso": uso,
    "preferencia": preferencia
}

df["score"] = df.apply(lambda row: calcular_score(row, perfil), axis=1)

recomendados = df.sort_values(by="score", ascending=False).head(5)

# =========================
# RESULTADOS
# =========================
st.subheader("🔥 Melhores opções para você")

for _, row in recomendados.iterrows():
    with st.container():
        col1, col2 = st.columns([1, 3])

        with col1:
            st.image("https://via.placeholder.com/150", width=120)

        with col2:
            st.markdown(f"### {row['nome']}")
            st.write(f"💰 Preço: R$ {row['preco']}")
            st.write(f"⚡ RAM: {row['ram']}GB | SSD: {row['ssd']}GB")
            st.write(f"🎮 GPU: {'Dedicada' if row['gpu'] else 'Integrada'}")
            st.write(f"🎒 Peso: {row['peso']}kg")
            st.progress(min(row["score"]/20, 1.0))

# =========================
# INSIGHTS IA
# =========================
st.subheader("🧠 Análise Inteligente")

if uso == "gamer":
    st.info("Recomendamos notebooks com GPU dedicada e no mínimo 16GB RAM.")
elif uso == "trabalho":
    st.info("Foque em portabilidade e bateria.")
else:
    st.info("Custo-benefício é a melhor escolha para estudos.")

# =========================
# FUTURO (HOOK)
# =========================
st.markdown("---")
st.markdown("🚀 Em breve: IA conversacional estilo ChatGPT recomendando notebooks!")
