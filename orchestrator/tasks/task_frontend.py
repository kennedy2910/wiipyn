from crewai import Task
from agents.agent_frontend import frontend_agent

task_frontend = Task(
    description="""
    Criar funções de consumo de API para o frontend.
    Só gerar após o backend estar consistente.
    """,
    expected_output="Funções utilitárias em TXT.",
    agent=frontend_agent
)
