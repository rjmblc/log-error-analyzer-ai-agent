import logging

from crewai.tools import tool


logger = logging.getLogger(__name__)

# @tool("log_analyzer_tool")
# def analyzer_tool(query: str) -> str:
#     """
#     Analyze an application error log and return a basic result.
#     """
#     return f"Error log received: {query}"


@tool("log_analyzer_tool")
def analyzer_tool(query: str) -> dict:
    """
    Analyze an application error log and detect known technical error patterns.

    The tool examines the provided error log for known exception types,
    error keywords, and technical indicators. It returns factual findings
    that help the agent determine the error category, probable root cause,
    severity, and recommended fix.

    Args:
        query: The application error log or exception message to analyze.

    Returns:
        A dictionary containing detected error patterns and technical indicators.
    """

    logger.info(
        "Analyzing error log containing %d characters",
        len(query)
    )

    normalized_query = query.lower()

    error_patterns = {
        "database_connectivity": [
            "connection refused",
            "could not connect",
            "connection failed",
            "database unavailable",
            "mongodb",
            "mysql",
            "postgresql",
            "sqlserver",
        ],
        "authentication": [
            "authentication failed",
            "invalid credentials",
            "unauthorized",
            "invalid token",
            "access token expired",
        ],
        "authorization": [
            "forbidden",
            "permission denied",
            "access denied",
            "insufficient privileges",
        ],
        "timeout": [
            "timeout",
            "timed out",
            "connection timeout",
            "read timeout",
            "request timeout",
        ],
        "network": [
            "network unreachable",
            "host unreachable",
            "dns resolution failed",
            "connection reset",
            "socket error",
        ],
        "memory": [
            "outofmemoryerror",
            "out of memory",
            "memoryerror",
            "heap space",
            "memory limit exceeded",
        ],
        "dependency": [
            "modulenotfounderror",
            "importerror",
            "no module named",
            "dependency not found",
            "package not found",
        ],
        "file_system": [
            "filenotfounderror",
            "no such file or directory",
            "disk full",
            "permissionerror",
        ],
        "application_code": [
            "typeerror",
            "valueerror",
            "keyerror",
            "indexerror",
            "attributeerror",
            "nullpointerexception",
        ],
    }

    detected_patterns = []
    matched_keywords = []

    for category, keywords in error_patterns.items():
        category_matches = [
            keyword
            for keyword in keywords
            if keyword in normalized_query
        ]

        if category_matches:
            detected_patterns.append(category)
            matched_keywords.extend(category_matches)

    if not detected_patterns:
        detected_patterns.append("unknown")

    result = {
        "detected_patterns": detected_patterns,
        "matched_keywords": matched_keywords,
        "log_length": len(query),
        "has_stack_trace": "traceback" in normalized_query,
    }

    logger.info(
        "Log analysis completed. Detected %d pattern(s)",
        len(detected_patterns)
    )

    return result
