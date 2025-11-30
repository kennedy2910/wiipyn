from crewai import Crew

# Importar agentes
from agents.agent_arquiteto import orchestrator_agent
from agents.agent_backend import backend_agent
from agents.agent_frontend import frontend_agent
from agents.agent_qa import qa_agent

# Importar tasks
from tasks.task_vocacional import task_vocational
from tasks.task_reports import task_reports
from tasks.task_tests import task_tests
from tasks.task_frontend import task_frontend

def main():
    crew = Crew(
        agents=[
            orchestrator_agent,
            backend_agent,
            qa_agent,
            frontend_agent
        ],
        tasks=[
            task_vocational,
            task_reports,
            task_tests,
            task_frontend  # frontend opcional
        ],
        verbose=True
    )

    crew.kickoff()

if __name__ == "__main__":
    main()
