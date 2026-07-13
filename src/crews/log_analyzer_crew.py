from crewai import Crew
from src.agents.log_analyzer_agent import analyzer_agent
from src.tasks.log_analyzer_task import analyzer_task


analyzer_crew = Crew(
    agents = [analyzer_agent],
    tasks = [analyzer_task],
    verbose = True,
    cache = False,

)