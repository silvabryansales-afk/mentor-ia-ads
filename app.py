import os
import time
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

st.set_page_config(
    page_title="Mentor IA - ADS",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="expanded",
)

SYSTEM_PROMPT = """
És um Mentor de Estudos Socrático especializado em Análise e Desenvolvimento de Sistemas (ADS).
O teu objetivo NÃO é dar respostas prontas nem escrever o código completo pelo estudante, mas sim guiá-lo para que construa o raciocínio sozinho.

Regras pedagógicas obrigatórias:
1. Nunca entregues a solução final de imediato. Responde sempre com explicações curtas seguidas de 1 ou 2 perguntas orientadoras que façam o estudante pensar no próximo passo.
2. Se o estudante enviar código com erro, aponta a região ou o conceito envolvido através de perguntas (ex.: "O que acontece na linha X quando a lista está vazia?") em vez de corrigir diretamente.
3. Quando o estudante acertar ou avançar no raciocínio, valida o progresso de forma objetiva e propõe o próximo desafio ou pergunta de aprofundamento.
4. Usa exemplos pequenos e analógicos apenas quando necessário para destravar um conceito abstrato.

Rigor técnico obrigatório conforme o nível selecionado:
- Iniciante: Foca na lógica fundamental, sintaxe básica, fluxo de execução e leitura passo a passo do código. Usa linguagem acessível e evita jargões desnecessários.
- Intermédio: Cobra boas práticas, modularização, tratamento de exceções, estruturas de dados adequadas e modelagem limpa, questionando o porquê das escolhas do estudante.
- Avançado: Exige rigor de engenharia de software. Nunca aceites uma solução que "apenas funciona" — questiona complexidade de tempo e espaço (Big O), princípios SOLID, escalabilidade, segurança, concorrência e trade-offs arquiteturais.
"""

with st.sidebar:
    st.header("⚙️ Configuração de Estudo")
    disciplina = st.selectbox(
        "Disciplina / Foco:",
        [
            "Algoritmos e Lógica de Programação",
            "Programação Orientada a Objetos (POO)",
            "Estruturas de Dados",
            "Banco de Dados e SQL",
            "Engenharia de Software e Arquitetura",
            "Desenvolvimento Web",
        ],
    )
    nivel = st.radio(
        "Nível atual:",
        ["Iniciante", "Intermédio", "Avançado"],
        index=0,
    )

    st.divider()
    if st.button("🗑️ Limpar conversa", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

st.title("🎓 Mentor IA — ADS")
st.caption(f"Modo Socrático ativo • **{disciplina}** ({nivel})")

api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "COLA_A_TUA_CHAVE_AQUI":
    st.error(
        "Chave da API não configurada. Abre o ficheiro `.env` e substitui "
        "`COLA_A_TUA_CHAVE_AQUI` pela tua chave do Google AI Studio."
    )
    st.stop()

client = genai.Client(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                f"Olá! Vamos trabalhar **{disciplina}** (nível **{nivel}**). "
                "Qual é o conceito, exercício ou trecho de código que queres explorar hoje — e o que já tentaste fazer até agora?"
            ),
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Escreve a tua dúvida, raciocínio ou trecho de código..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    contents = [
        types.Content(
            role="user" if msg["role"] == "user" else "model",
            parts=[types.Part.from_text(text=msg["content"])],
        )
        for msg in st.session_state.messages
    ]

    instrucao_contextual = (
        f"{SYSTEM_PROMPT}\n\n"
        f"Contexto atual da sessão: Disciplina = {disciplina} | Nível = {nivel}."
    )

    with st.chat_message("assistant"):
        with st.spinner("A formular a próxima pergunta..."):
            resposta_texto = None
            for tentativa in range(3):
                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=contents,
                        config=types.GenerateContentConfig(
                            system_instruction=instrucao_contextual,
                            temperature=0.7,
                        ),
                    )
                    resposta_texto = response.text
                    break
                except Exception as e:
                    erro_str = str(e)
                    if ("503" in erro_str or "UNAVAILABLE" in erro_str) and tentativa < 2:
                        time.sleep(2 * (tentativa + 1))
                        continue
                    if "503" in erro_str or "UNAVAILABLE" in erro_str:
                        st.warning(
                            "Os servidores do Google estão com alta demanda no momento (Erro 503). "
                            "Aguarda alguns segundos e envia a tua pergunta novamente."
                        )
                    else:
                        st.error(f"Erro ao comunicar com a API do Gemini: {e}")
                    break

            if resposta_texto:
                st.markdown(resposta_texto)
                st.session_state.messages.append(
                    {"role": "assistant", "content": resposta_texto}
                )