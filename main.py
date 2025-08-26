import streamlit as st
import pandas as pd
from datetime import datetime
import mysql.connector

# --- CSS personalizado ---
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stApp {
        background: linear-gradient(135deg, #f8f9fa 60%, #e3e6f3 100%);
    }
    .big-title {
        font-size:2.5rem;
        color:#003366;
        font-weight:700;
        margin-bottom:0.5em;
    }
    .subtitle {
        font-size:1.3rem;
        color:#00509e;
        font-weight:600;
        margin-bottom:0.5em;
    }
    .stButton>button {
        background-color: #00509e;
        color: white;
        font-weight: 600;
        border-radius: 8px;
        padding: 0.5em 2em;
        margin-top: 1em;
    }
    .stButton>button:hover {
        background-color: #003366;
        color: #fff;
    }
    .metric-card {
        background: #fff;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.07);
        padding: 1em 2em;
        margin-bottom: 1em;
        display: inline-block;
    }
    .stDataFrame {
        background: #fff;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }
    </style>
""", unsafe_allow_html=True)

st.set_page_config(page_title="📊 DashBords Operacional", layout="wide")
st.sidebar.image('oetker.png', use_container_width=True)
st.sidebar.title('🏚️ Navegação')

nav = st.sidebar.selectbox(
    'Escolha a Página',
    ['🏚️ Home', '📊 Backlog Operação', '📁 Relação de DT´s Expedidas','🚚 Recebimento Veículos','💬 Fale Conosco']
)

if nav == '🏚️ Home':
    st.markdown('<div class="big-title">Bem-vindo ao Relatório de Planejamento Dr.Oetker</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="subtitle">Backlog logístico: o que é e por que acompanhar?</div>
    <p style="font-size:1.1rem;">
    O backlog logístico representa todas as demandas pendentes do processo de transporte, armazenagem e distribuição que ainda não foram concluídas. Ele é um dos principais indicadores de desempenho das operações, pois reflete diretamente na eficiência, no nível de serviço ao cliente e na capacidade de resposta da empresa.<br><br>
    Para reduzir impactos negativos, é essencial contar com um planejamento logístico estruturado, que organize os fluxos de entrada e saída, priorize entregas, alinhe recursos e antecipe gargalos operacionais. O equilíbrio entre a gestão do backlog e o planejamento garante maior previsibilidade, otimização de custos e aumento da satisfação dos clientes.<br><br>
    Na prática, acompanhar o backlog em tempo real e aplicar estratégias de planejamento logístico possibilita transformar desafios em oportunidades, tornando a operação mais ágil, confiável e competitiva.
    </p>
    """, unsafe_allow_html=True)

elif nav == '📊 Backlog Operação':
    st.markdown('<div class="big-title">📊 Backlog Operação</div>', unsafe_allow_html=True)
    df = pd.read_excel('Baklog Dr. Oetker.xlsx', sheet_name='Planejamento')
    cols_to_drop = ['Ano', 'Data Separação Sistema', 'Mês', 'Responsável Remessa']
    df = df.drop(cols_to_drop, axis=1)

    st.markdown('<div class="subtitle">Filtrar Dados por Status de Carregamento</div>', unsafe_allow_html=True)
    status_carregamento = st.selectbox(
        "Selecione o Status de Carregamento",
        df['Status Carregaento'].unique()
    )
    filtered_df = df[df['Status Carregaento'] == status_carregamento]
    st.dataframe(filtered_df, use_container_width=True)

    # Card de total de volumes
    total_volumes = filtered_df['Qtde Volumes'].sum()
    st.markdown(f'<div class="metric-card"><span style="font-size:1.2rem;">📦 Total de Volumes:</span> <b style="font-size:1.5rem;color:#00509e;">{total_volumes}</b></div>', unsafe_allow_html=True)

    # Gráfico por Transportador do filtro
    st.markdown('<div class="subtitle">Volumes por Transportador (Filtro Aplicado)</div>', unsafe_allow_html=True)
    volumes_por_transportador = filtered_df.groupby('Transportador')['Qtde Volumes'].sum()
    st.bar_chart(volumes_por_transportador)

    # Gráfico por Praça UF
    st.markdown('<div class="subtitle">Volumes por Praça (Filtro Aplicado)</div>', unsafe_allow_html=True)
    volumes_por_uf = filtered_df.groupby('UF')['Qtde Volumes'].sum()
    st.bar_chart(volumes_por_uf)

elif nav == '📁 Relação de DT´s Expedidas':
    st.markdown('<div class="big-title">📁 Relação de DT´s Expedidas</div>', unsafe_allow_html=True)
    dts = pd.read_excel('Relatório Dts Expedidas.xlsx')
    total_dts = len(dts)
    st.markdown(f'<div class="metric-card"><span style="font-size:1.2rem;">📄 Total Documentos Expedidos no dia hoje:</span> <b style="font-size:1.5rem;color:#00509e;">{total_dts}</b></div>', unsafe_allow_html=True)
    st.dataframe(dts, use_container_width=True)

elif nav == '🚚 Recebimento Veículos':
    st.markdown('<div class="big-title">🚚 Relação de Veículos Pendentes de Recebimento</div>', unsafe_allow_html=True)
    veiculos = pd.read_excel('Veiculos_Portaria.xlsx')
    veiculos = veiculos[veiculos['CLIENTE'] == "DR.OETKER"]
    colunas_drop = [col for col in veiculos.columns if "Unnamed" in col]
    veiculos = veiculos.drop(colunas_drop, axis=1)
    veiculos = veiculos.drop(['ORIGEM', 'MODELO', 'DATA-STATUS', 'HORA STATUS'], axis=1)
    veiculos = veiculos[veiculos['STATUS'] == "PENDENTE"]
    st.dataframe(veiculos, use_container_width=True)
    total_veiculos = veiculos['PLACA'].nunique()
    st.markdown(f'<div class="metric-card"><span style="font-size:1.2rem;">🚚 Total de Veículos Pendentes de Recebimento:</span> <b style="font-size:1.5rem;color:#00509e;">{total_veiculos}</b></div>', unsafe_allow_html=True)

elif nav == '💬 Fale Conosco':
    st.markdown('<div class="big-title">💬 Fale Conosco</div>', unsafe_allow_html=True)
    st.markdown("""
    <p style="font-size:1.1rem;">
    Se você tiver alguma dúvida, sugestão ou precisar de ajuda, não hesite em entrar em contato conosco!
    </p>
    """, unsafe_allow_html=True)

    nome = st.text_input("Seu Nome")
    email = st.text_input("Seu Email")
    assunto = st.selectbox("Assunto", ["Duvida", "Sugestao", "Problema"])
    mensagem = st.text_area("Sua Mensagem")

    def enviar_para_mysql(nome, email, assunto, mensagem):
        try:
            conexao = mysql.connector.connect(
                user='solution_bi',
                password='J3aQqCZ5j32Eq@',
                host='solution_bi.mysql.dbaas.com.br',
                port=3306,
                database='solution_bi'
            )
            cursor = conexao.cursor()
            cursor.execute(
                "INSERT INTO fale_conosco (nome, email, assunto, mensagem) VALUES (%s, %s, %s, %s)",
                (nome, email, assunto, mensagem)
            )
            conexao.commit()
            cursor.close()
            conexao.close()
            st.success("Mensagem enviada com sucesso! Entraremos em contato em breve.")
        except Exception as e:
            st.error(f"Erro ao enviar mensagem: {str(e)}")

    if st.button("Enviar"):
        if nome and email and mensagem:
            enviar_para_mysql(nome, email, assunto, mensagem)
        else:
            st.warning("Por favor, preencha nome, email e mensagem.")

    st.markdown('---')

# Rodapé personalizado
st.markdown("""
    <hr style="border:1px solid #e3e6f3; margin-top:2em; margin-bottom:1em;">
    <div style="text-align:center; color:#888; font-size:1rem;">
        Desenvolvido por <b>Williams Rodrigues</b> • Dr. Oetker • 2025
    </div>
""", unsafe_allow_html=True)

