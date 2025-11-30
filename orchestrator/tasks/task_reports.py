from crewai import Task
from agents.agent_backend import backend_agent

task_reports = Task(
    description="""
    Criar módulo Reports completo em:

    backend/app/modules/reports/

    Arquivos:
    - models.py
    - schemas.py
    - services.py
    - router.py

    Deve integrar-se ao módulo Vocacional.
    """,
    expected_output="Blocos TXT delimitados corretamente.",
    agent=backend_agent
)

