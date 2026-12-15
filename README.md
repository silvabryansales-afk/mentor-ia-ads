# 🎓 Mentor IA — ADS (Modo Socrático)

Aplicação web de Inteligência Artificial generativa desenvolvida em **Python** e **Streamlit**, projetada como um tutor socrático para estudantes de **Análise e Desenvolvimento de Sistemas (ADS)**.

Em vez de entregar respostas prontas ou código completo, o sistema utiliza Engenharia de Prompt para guiar o raciocínio lógico e arquitetural do estudante por meio de perguntas orientadoras adaptadas ao seu nível de conhecimento.

---

## 🚀 Funcionalidades

- **Método Socrático Ativo:** Restrições pedagógicas no *System Prompt* que impedem a IA de resolver exercícios diretamente, estimulando a autonomia e o pensamento crítico.
- **Trilhas de Disciplinas de ADS:** Foco direcionado para *Algoritmos e Lógica*, *POO*, *Estruturas de Dados*, *Banco de Dados e SQL*, *Engenharia de Software* e *Desenvolvimento Web*.
- **Rigor Adaptativo por Nível:**
  - **Iniciante:** Foco em sintaxe, lógica fundamental e leitura passo a passo.
  - **Intermédio:** Cobrança de boas práticas, modularização, tratamento de exceções e estruturas adequadas.
  - **Avançado:** Rigor de engenharia de software com análise de complexidade (Big O), princípios SOLID, escalabilidade e *trade-offs* arquiteturais.
- **Resiliência de Rede:** Tratamento automático de retentativas (*retry* com *backoff*) para lidar com picos temporários de demanda na API (Erro `503`).
- **Memória Contextual:** Gerenciamento de histórico de diálogo por sessão via `st.session_state`.

---

## 🛠️ Arquitetura e Tecnologias

- **Linguagem:** Python 3.10+
- **Interface Web:** [Streamlit](https://streamlit.io/)
- **Motor de IA:** Google GenAI SDK (`google-genai`) utilizando o modelo `gemini-3.5-flash-lite`
- **Segurança:** Isolamento de credenciais via variáveis de ambiente (`python-dotenv`) e exclusão de ficheiros sensíveis via `.gitignore`

### Estrutura do Projeto

```text
mentor-ia-ads/
├── .env               # Chave da API (ignorado pelo Git)
├── .gitignore         # Regras de exclusão de ficheiros sensíveis e ambiente virtual
├── app.py             # Código principal (interface, prompt socrático, estado e API)
├── requirements.txt   # Dependências do projeto
└── README.md          # Documentação técnica
```

---

## ⚙️ Como Executar Localmente

### 1. Pré-requisitos
- Python instalado na máquina
- Uma chave de API gratuita gerada no [Google AI Studio](https://aistudio.google.com/)

### 2. Instalação
Clone este repositório e acesse a pasta do projeto:
```bash
git clone https://github.com/silvabryansales-afk/mentor-ia-ads.git
cd mentor-ia-ads
```

Crie e ative o ambiente virtual (exemplo no Windows PowerShell):
```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:
```bash
pip install -r requirements.txt
```

### 3. Configuração da Chave de API
Crie um arquivo chamado `.env` na raiz do projeto e adicione a sua chave:
```env
GEMINI_API_KEY=sua_chave_do_google_ai_studio_aqui
```

### 4. Execução
Inicie o servidor local do Streamlit:
```bash
streamlit run app.py
```
A aplicação ficará disponível em `http://localhost:8501`.