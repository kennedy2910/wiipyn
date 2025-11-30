from crewai import Task
from agents.agent_qa import qa_agent

task_tests = Task(
    description="""
    Criar suite completa de testes em formato TXT:

    - test_wiipyn.py
    - Uso de SQLite in-memory
    - Testar Vocacional, Reports, Auth e integrações
    """,
    expected_output="Bloco TXT contendo test_wiipyn.py",
    agent=qa_agent
)
