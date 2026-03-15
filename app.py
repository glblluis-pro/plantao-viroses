import streamlit as st
import random
import time

# 1. Configuração e Estética
st.set_page_config(page_title="Plantão Médico: Viroses", page_icon="🧪", layout="wide")

# CSS Customizado para um visual "Medical Dark/Light Mode"
st.markdown("""
    <style>
    .main { background-color: #f0f4f8; }
    .stButton>button { width: 100%; border-radius: 20px; height: 3em; background-color: #004a99; color: white; }
    .prontuario-card {
        background-color: white;
        padding: 30px;
        border-radius: 15px;
        border-left: 10px solid #004a99;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        color: #1e1e1e;
        margin-bottom: 20px;
    }
    .instrucoes { font-size: 0.9em; color: #555; }
    </style>
    """, unsafe_allow_html=True)

# 2. Banco de Dados Robusto (Exemplo de 3 níveis)
casos = [
    {"nivel": "🟢 Iniciante", "titulo": "O Pequeno Atleta", "texto": "Paciente: Pedro, 6 anos. Acordou com 'pernas pesadas'. Teve febre leve e dor de garganta há 10 dias. Exame: paralisia flácida na perna esquerda. Família parou vacinação aos 1 ano de idade."},
    {"nivel": "🟡 Intermediário", "titulo": "O Café Sem Cheiro", "texto": "Paciente: Felipe, 28 anos. Tosse seca, fadiga e perda total de olfato e paladar. Dificuldade respiratória leve. O agente utiliza a proteína Spike para invasão celular."},
    {"nivel": "🔴 Especialista", "titulo": "A Facada no Olho", "texto": "Paciente: Tiago, 33 anos. Dor retro-orbital intensa. Manchas vermelhas no corpo. Plaquetas baixas. O uso de AAS (Aspirina) é estritamente proibido neste quadro."},
    # Adicione os outros 12 casos seguindo este padrão...
]

# 3. Barra Lateral (Sidebar)
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/medical-history.png", width=100)
    st.title("Instruções do Plantão")
    st.info("""
    1. Sorteie um paciente.
    2. Consulte seu material didático.
    3. Preencha o Laudo com precisão técnica.
    4. Gere o código de validação e envie ao professor.
    """)
    st.markdown("---")
    st.write("🩺 **Status do Hospital:** Lotado")

# 4. Painel Principal
st.title("🏥 Centro de Investigação Epidemiológica")
st.write(f"Bem-vindo, Professor Gabriel. Hoje é {time.strftime('%d/%m/%Y')}")

col1, col2 = st.columns([1, 1])

with col1:
    if st.button("Sorteie um Novo Paciente 🎲"):
        st.session_state.caso = random.choice(casos)
        st.session_state.laudo_pronto = False

if 'caso' in st.session_state and st.session_state.caso:
    c = st.session_state.caso
    
    with col1:
        st.markdown(f"### 📋 Prontuário Selecionado")
        st.markdown(f"""
        <div class="prontuario-card">
            <h4>{c['titulo']}</h4>
            <p><strong>Nível de Dificuldade:</strong> {c['nivel']}</p>
            <hr>
            <p>{c['texto']}</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("### 📝 Laudo Médico Digital")
        with st.form("laudo_form"):
            nome = st.text_input("Identificação do Médico (Aluno)")
            turma = st.radio("Turma", ["1ª Série A", "1ª Série B"], horizontal=True)
            diag = st.text_input("Hipótese Diagnóstica")
            pista = st.text_area("Evidência Clínica (O que no texto confirma sua suspeita?)")
            prev = st.text_area("Plano de Prevenção (Profilaxia)")
            
            if st.form_submit_button("Finalizar Atendimento"):
                if nome and diag:
                    st.balloons()
                    st.success("✅ Atendimento Finalizado! Copie o laudo abaixo.")
                    codigo = f"BIO-{random.randint(100, 999)}-{nome[:3].upper()}"
                    laudo_texto = f"""
--- LAUDO DE INVESTIGAÇÃO ---
MÉDICO: {nome} | TURMA: {turma}
PACIENTE: {c['titulo']}
DIAGNÓSTICO: {diag}
EVIDÊNCIA: {pista}
PROFILAXIA: {prev}
AUTENTICAÇÃO: {codigo}
-----------------------------
"""
                    st.code(laudo_texto)
                else:
                    st.warning("⚠️ Preencha todos os campos antes de finalizar.")
else:
    st.write("Aguardando sorteio de paciente...")
