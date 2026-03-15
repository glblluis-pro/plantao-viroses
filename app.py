import streamlit as st
import random

# Configuração da página
st.set_page_config(page_title="Investigação Clínica: Viroses", page_icon="🏥", layout="centered")

# Estilização visual do prontuário
st.markdown("""
    <style>
    .prontuario {
        background-color: #f8f9fa;
        padding: 25px;
        border-radius: 12px;
        border-left: 8px solid #d32f2f;
        color: #212121;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        line-height: 1.6;
    }
    </style>
    """, unsafe_allow_html=True)

# Banco de dados com os 15 casos clínicos
casos = [
    {"id": 1, "titulo": "Caso 01: O Pequeno Atleta", "texto": "Paciente: 6 anos. Ativo, mas acordou com 'pernas pesadas' após febre leve há 10 dias. Exame: paralisia flácida na perna esquerda. Histórico vacinal incompleto (VIP/VOP)."},
    {"id": 2, "titulo": "Caso 02: O Pós-Festa", "texto": "Paciente: 5 anos. Tosse seca, fotofobia e coriza. Febre alta. Manchas avermelhadas iniciaram atrás da orelha. Pista: pontos brancos (Sinal de Koplik) na mucosa bucal."},
    {"id": 3, "titulo": "Caso 03: O Inchaço Facial", "texto": "Paciente: 11 anos. Dor aguda ao mastigar. Inchaço elástico abaixo da orelha que apaga o ângulo da mandíbula. Risco de evolução para orquite."},
    {"id": 4, "titulo": "Caso 04: O Contato Suspeito", "texto": "Paciente: 7 anos. Febre de 37.8°C e manchas rosadas leves. Gânglios inchados na nuca. Teve contato com gestante. Risco de síndrome congênita."},
    {"id": 5, "titulo": "Caso 05: A Coceira Intensa", "texto": "Paciente: 8 anos. Vesículas (bolhas) no peito, rosto e couro cabeludo em vários estágios (mancha, bolha e crosta). Altamente contagioso."},
    {"id": 6, "titulo": "Caso 06: A Fadiga Crônica", "texto": "Paciente: 42 anos. Perda de 15kg, suores noturnos. Candidíase oral e pneumonia rara. Baixa contagem de linfócitos T-CD4."},
    {"id": 7, "titulo": "Caso 07: O Achado em Exame", "texto": "Paciente: 21 anos. Verrugas com aspecto de 'couve-flor' na região genital. Agente associado ao câncer de colo de útero."},
    {"id": 8, "titulo": "Caso 08: A Recorrência", "texto": "Paciente: 25 anos. Formigamento seguido de bolhas agrupadas que queimam. Sintomas voltam em períodos de estresse ou baixa imunidade."},
    {"id": 9, "titulo": "Caso 09: O Mal-estar Súbito", "texto": "Paciente: 30 anos. Náuseas, urina cor de café, olhos amarelados. Histórico de ferimento com agulha usada. Sem vacinação completa."},
    {"id": 10, "titulo": "Caso 10: A Descoberta Tardia", "texto": "Paciente: 55 anos. Enzimas hepáticas alteradas. Histórico de transfusão de sangue antes de 1990. Evolução silenciosa para cirrose."},
    {"id": 11, "titulo": "Caso 11: O Quadro Agudo", "texto": "Paciente: 19 anos. Febre súbita de 40°C e dor muscular severa. Vírus com proteínas H e N sujeitas a mutações constantes."},
    {"id": 12, "titulo": "Caso 12: A Perda de Sentidos", "texto": "Paciente: 28 anos. Perda de olfato e paladar (anosmia/ageusia). Dificuldade respiratória. Uso da proteína Spike para invasão celular."},
    {"id": 13, "titulo": "Caso 13: A Dor Ocular", "texto": "Paciente: 33 anos. Dor retro-orbital intensa. Manchas vermelhas e plaquetas baixas. Contraindicação de uso de ácido acetilsalicílico."},
    {"id": 14, "titulo": "Caso 14: A Preocupação Materna", "texto": "Paciente: 24 anos, gestante. Manchas rosadas e conjuntivite seca. Risco comprovado de microcefalia fetal."},
    {"id": 15, "titulo": "Caso 15: A Dor Articular", "texto": "Paciente: 60 anos. Juntas inchadas e extremamente doloridas após febre. O nome da doença significa 'aquele que se dobra'."}
]

st.title("🏥 Sistema de Investigação Clínica")
st.markdown("Analise o prontuário e preencha o laudo médico abaixo.")
st.divider()

if 'caso' not in st.session_state:
    st.session_state.caso = None

if st.button("Sortear Novo Paciente 🎲"):
    st.session_state.caso = random.choice(casos)

if st.session_state.caso:
    c = st.session_state.caso
    st.subheader(f"📋 Prontuário: {c['titulo']}")
    st.markdown(f'<div class="prontuario">{c["texto"]}</div>', unsafe_allow_html=True)
    
    with st.form("laudo_digital"):
        st.write("### 📝 Laudo do Especialista")
        nome_estudante = st.text_input("Identificação do Aluno")
        diag = st.text_input("Diagnóstico (Nome da Doença)")
        agente = st.text_input("Agente Etiológico")
        pista = st.text_area("Evidência do texto que confirma o diagnóstico")
        prevencao = st.text_area("Medidas Profiláticas (Prevenção)")
        
        if st.form_submit_button("Gerar Relatório Final"):
            if nome_estudante and diag:
                st.success("Laudo concluído com sucesso!")
                relatorio = f"""
                --- RELATÓRIO MÉDICO ---
                ALUNO: {nome_estudante}
                CASO: {c['titulo']}
                DIAGNÓSTICO: {diag}
                AGENTE: {agente}
                EVIDÊNCIA: {pista}
                PREVENÇÃO: {prevencao}
                VALIDAÇÃO: BIO-{random.randint(1000, 9999)}
                """
                st.code(relatorio)
                st.info("Copie o texto acima para enviar sua atividade.")
else:
    st.info("Clique no botão para sortear um caso clínico.")