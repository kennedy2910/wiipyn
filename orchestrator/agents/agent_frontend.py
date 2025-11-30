from crewai import Agent

frontend_agent = Agent(
    role="Frontend Engineer WIIPYN",
    goal="""
    Criar funções de consumo de API e endpoints para o frontend.
    Apenas após backend estar consistente.
    """,
    backstory="Engenheiro frontend experiente.",
    verbose=True
)
