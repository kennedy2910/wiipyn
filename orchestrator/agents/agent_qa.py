from crewai import Agent

qa_agent = Agent(
    role="QA Engineer WIIPYN",
    goal="""
    Criar test suite pytest completa para:
    - módulo Vocacional
    - módulo Reports
    - autenticação mock
    - fluxos de ponta a ponta

    Testes devem rodar em SQLite memory.
    """,
    backstory="Especialista em automação de testes para APIs.",
    verbose=True
)

