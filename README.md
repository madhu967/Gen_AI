# Gen AI Learning Project

A collection of Python examples for learning generative AI, LangChain, retrieval-augmented generation (RAG), agents, and LangGraph. The repository includes runnable apps, Jupyter notebooks, sample data, and a human-reviewed blog generator.

## Repository structure

```text
Gen_Ai/
├── apps/
│   ├── 01_qna_bot.py
│   ├── 02_google_agent.py
│   ├── 03_qna_bot_with_groq.py
│   ├── 04_sql_agent.py
│   ├── 05_rag_agent.py
│   ├── 06_langgraph_qna_bot.py
│   └── my_tasks.db
├── data/
│   ├── data_science_syllabus.pdf
│   ├── employee_records.csv
│   ├── medical_report.pdf
│   └── speech.txt
├── doc_files/                    # PDF inputs for document/RAG examples
├── notebooks/
│   ├── 01_BASIC_OPENAI.ipynb
│   ├── 02_Langchain_Google_genai.ipynb
│   ├── 03_Multiple_models.ipynb
│   ├── 04_prompt_chains.ipynb
│   ├── 05_Memory_Management.ipynb
│   ├── 06_Structured_Output.ipynb
│   ├── 07_Ollama_app.ipynb
│   ├── 08_Groq_Langchain.ipynb
│   ├── 09_Streaming_response.ipynb
│   ├── 10_Basic_agents.ipynb
│   ├── 11_google_search_agent.ipynb
│   ├── 12_rag_load_document.ipynb
│   ├── 13_rag_splitter.ipynb
│   ├── 14_Vector_emdeddings.ipynb
│   ├── 15_rag_based_pdf_qna_bot.ipynb
│   ├── 16_Rag_ai_agent.ipynb
│   ├── 17_pydantic_data_validation.ipynb
│   ├── 18_basic_langgraph.ipynb
│   ├── 19_langgraph_qna_bot.ipynb
│   ├── 20_multi_ai_agent.ipynb
│   ├── 21_rag_with_graph.ipynb
│   ├── 22_human_in_the_loop.ipynb
│   ├── Token_TokenId.ipynb
│   ├── Token_TokenId-checkpoint.ipynb
│   ├── blog_generator_agent/
│   │   ├── agents.py
│   │   ├── blog_notebook.ipynb
│   │   ├── graph.py
│   │   └── state.py
│   └── vector_db/                # Persisted Chroma vector-store data
├── .gitignore
└── requirements.txt
```

## Contents

### Applications

| File | Overview |
|---|---|
| `apps/01_qna_bot.py` | Streamlit Q&A app using Google Gemini |
| `apps/02_google_agent.py` | Terminal agent with Groq and Google Search |
| `apps/03_qna_bot_with_groq.py` | Streaming Streamlit agent with Groq and Google Search |
| `apps/04_sql_agent.py` | Streamlit task manager using a SQL agent and SQLite |
| `apps/05_rag_agent.py` | PDF upload and question answering with RAG |
| `apps/06_langgraph_qna_bot.py` | Terminal chatbot built with LangGraph |

### Notebooks

The numbered notebooks form a progression: model providers and prompts (01–04), memory and structured output (05–06), local models, streaming, and agents (07–11), document processing and RAG (12–16), then Pydantic, LangGraph, multi-agent workflows, and human review (17–22). The two `Token_TokenId` notebooks are additional token experiments.

`notebooks/blog_generator_agent/` is a modular LangGraph example: `agents.py` defines model prompts, `state.py` defines workflow state, `graph.py` defines the graph and review steps, and `blog_notebook.ipynb` demonstrates the workflow.

## Technologies

- **Python** — application and notebook language
- **LangChain** — model integrations, prompt chains, tools, agents, and document processing
- **LangGraph** — stateful and human-in-the-loop workflows
- **Streamlit** — browser interfaces for selected apps
- **Model providers** — OpenAI, Google Gemini, Groq, Anthropic, and local Ollama examples
- **RAG and storage** — embeddings, text splitters, Chroma, SQLite, and PDF loaders
- **Supporting libraries** — Pydantic, LangChain Community integrations, Beautiful Soup, Wikipedia, and Jupyter

The installed packages are listed in [`requirements.txt`](requirements.txt).

## Setup

Use Python 3.12 and install the listed dependencies from the repository root:

```bash
python -m venv .venv
```

Activate the environment for your platform, then run:

```bash
python -m pip install -r requirements.txt
```

Create a repository-root `.env` file containing only the API keys needed by the example you want to run. Common providers used here require keys such as `OPENAI_API_KEY`, `GOOGLE_API_KEY`, `GROQ_API_KEY`, `SERPER_API_KEY`, or `ANTHROPIC_API_KEY`. Never commit real credentials. Ollama examples additionally require a separately installed local Ollama service and model.

Open notebooks with VS Code or Jupyter and select the project environment as the kernel. Run cells in order. Some notebook outputs are saved from earlier executions and may not match the current code or provider behavior.

## Notes

- Run Streamlit applications from the repository root, for example: `streamlit run apps/01_qna_bot.py`.
- The SQL app uses SQLite; `apps/my_tasks.db` is local database data.
- `notebooks/vector_db/` contains persisted vector-store data and is not source code.
- The PDF RAG app can write uploaded documents under `doc_files/`. Do not upload or commit private documents unless you are authorized to share them with the configured model provider.
- Hosted model and search APIs may incur charges and are subject to provider quotas and model availability.
