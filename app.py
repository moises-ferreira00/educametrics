import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# Configuração da Página
st.set_page_config(
    page_title="EducaMetrics - Dashboard Acadêmico",
    page_icon="🎓",
    layout="wide"
)

# Título Principal
st.title("🎓 EducaMetrics: Dashboard de Desempenho Acadêmico")
st.markdown("Painel gerencial para monitoramento de notas, frequência e status de aprovação dos alunos.")

# Simulação de base de dados realista da faculdade
@st.cache_data
def carregar_dados_academicos():
    np.random.seed(42)
    n_alunos = 300
    
    cursos = ['Engenharia de Software', 'Administração', 'Ciência da Computação', 'Enfermagem', 'Direito']
    
    dados = {
        'id_aluno': range(101, 101 + n_alunos),
        'curso': np.random.choice(cursos, size=n_alunos),
        'nota_prova1': np.random.uniform(4.0, 10.0, size=n_alunos),
        'nota_prova2': np.random.uniform(3.5, 10.0, size=n_alunos),
        'frequencia_pct': np.random.randint(60, 100, size=n_alunos),
        'horas_estudo_semana': np.random.randint(2, 25, size=n_alunos)
    }
    
    df = pd.DataFrame(dados)
    
    # Calculando média final
    df['media_final'] = (df['nota_prova1'] * 0.4) + (df['nota_prova2'] * 0.6)
    
    # Definindo Status do Aluno
    conditions = [
        (df['media_final'] >= 7.0) & (df['frequencia_pct'] >= 75),
        (df['media_final'] >= 5.0) & (df['media_final'] < 7.0) & (df['frequencia_pct'] >= 75)
    ]
    choices = ['Aprovado', 'Em Recuperação']
    df['status'] = np.select(conditions, choices, default='Reprovado')
    
    return df

df_alunos = carregar_dados_academicos()

# --- BARRA LATERAL (Filtros Interativos) ---
st.sidebar.header("🔍 Filtros do Painel")
curso_selecionado = st.sidebar.selectbox(
    "Filtrar por Curso:",
    options=['Todos'] + list(df_alunos['curso'].unique())
)

if curso_selecionado != 'Todos':
    df_filtrado = df_alunos[df_alunos['curso'] == curso_selecionado]
else:
    df_filtrado = df_alunos

# --- INDICADORES PRINCIPAIS (KPIs) ---
col1, col2, col3, col4 = st.columns(4)

total_alunos = len(df_filtrado)
media_geral = df_filtrado['media_final'].mean()
taxa_aprovacao = (len(df_filtrado[df_filtrado['status'] == 'Aprovado']) / total_alunos) * 100
frequencia_media = df_filtrado['frequencia_pct'].mean()

col1.metric("Total de Alunos", f"{total_alunos}")
col2.metric("Média Geral da Turma", f"{media_geral:.2f}")
col3.metric("Taxa de Aprovação", f"{taxa_aprovacao:.1f}%")
col4.metric("Frequência Média", f"{frequencia_media:.1f}%")

st.markdown("---")

# --- GRÁFICOS VISUAIS ---
col_graf1, col_graf2 = st.columns(2)

with col_graf1:
    st.subheader("📊 Distribuição de Alunos por Status")
    fig_status = px.pie(
        df_filtrado, 
        names='status', 
        hole=0.4,
        color='status',
        color_discrete_map={'Aprovado': '#2ecc71', 'Em Recuperação': '#f1c40f', 'Reprovado': '#e74c3c'}
    )
    st.plotly_chart(fig_status, use_container_width=True)

with col_graf2:
    st.subheader("📈 Horas de Estudo vs. Média Final")
    fig_scatter = px.scatter(
        df_filtrado, 
        x='horas_estudo_semana', 
        y='media_final', 
        color='status',
        color_discrete_map={'Aprovado': '#2ecc71', 'Em Recuperação': '#f1c40f', 'Reprovado': '#e74c3c'},
        labels={'horas_estudo_semana': 'Horas de Estudo por Semana', 'media_final': 'Média Final'}
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

# --- TABELA DE DADOS DETALHADA ---
st.subheader("📋 Relatório Detalhado de Alunos")
st.dataframe(df_filtrado[['id_aluno', 'curso', 'nota_prova1', 'nota_prova2', 'media_final', 'frequencia_pct', 'status']], use_container_width=True)