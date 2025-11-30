from crewai import Task
from agents.agent_backend import backend_agent

task_vocational = Task(
    description="""
    Criar módulo Vocational completo em:

    backend/app/modules/assessments_voc/

    Arquivos obrigatórios:
    - models.py
    - schemas.py
    - service.py
    - router.py

    Seguir rigorosamente estrutura e imports do backend WIIPYN.
    """,
    expected_output="Blocos TXT delimitados com INÍCIO e FIM.",
    agent=backend_agent
)
