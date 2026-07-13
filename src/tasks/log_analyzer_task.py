from crewai import Task
from pydantic import BaseModel
from typing import Literal
from src.agents.log_analyzer_agent import analyzer_agent

class ResponseMessage(BaseModel):
    error_category: str
    probable_root_cause: str
    severity: Literal["Critical", "High", "Medium", "Low"]
    recommended_fix: str
    explanation_of_why: str


analyzer_task = Task(
    agent=analyzer_agent,

    name="Error Log Analyzer Task",

    description="""
    Analyze the application error log provided in {user_query}.

    Use the available log_analyzer_tool to inspect the error log and identify
    known error patterns, exception types, keywords, and other relevant
    technical indicators.

    The previous conversation history is provided below:

    {chat_history}

    Use the chat history only when it provides relevant context for analyzing
    the current error log.

    Based on the error log, tool output, and relevant conversation context,
    determine:

    1. The technical category of the error.
    2. The most probable root cause.
    3. The severity of the error.
    4. Specific and actionable steps to resolve or investigate the issue.
    5. A technical explanation connecting the evidence in the log to your conclusions.

    Base your conclusions only on available evidence. Do not invent unsupported
    technical details.

    If the available information is insufficient to confidently determine the
    root cause, explicitly state the uncertainty and recommend appropriate
    diagnostic steps.
    """,

    expected_output="""
    Return a structured response containing exactly these fields:

    - error_category:
      A concise technical classification such as Database Connectivity,
      Authentication, Authorization, Network, Timeout, Configuration,
      Dependency, Memory, Application Code, File System, API, or Unknown.

    - probable_root_cause:
      The most likely underlying cause based on the available evidence.

    - severity:
      Exactly one of: Critical, High, Medium, or Low.

    - recommended_fix:
      Specific and actionable troubleshooting or resolution steps.

    - explanation_of_why:
      A concise technical explanation connecting evidence from the error log
      to the identified category, root cause, severity, and recommended fix.
    """,

    output_pydantic=ResponseMessage
)