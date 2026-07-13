import logging

from src.crews.log_analyzer_crew import analyzer_crew


logger = logging.getLogger(__name__)


def analyze_log(request: list[dict]) -> dict:

    if not request:
        raise ValueError("Chat history cannot be empty")

    # Latest user message
    last_message = request[-1]
    question = last_message["content"]

    # Previous conversation history, excluding latest message
    history_without_last = request[:-1]

    logger.info(
        "Received log analysis request with %d characters",
        len(question)
    )

    input_data = {
        "user_query": question,
        "chat_history": history_without_last
    }

    # Execute CrewAI workflow
    result = analyzer_crew.kickoff(
        inputs=input_data
    )

    # Extract structured Pydantic output
    if result.pydantic:
        return result.pydantic.model_dump()

    raise ValueError(
        "CrewAI did not return the expected structured output"
    )