import os
import sys

# Add project root to sys.path BEFORE project imports
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
sys.path.insert(0, PROJECT_ROOT)

import requests
import streamlit as st

from src.config.settings import Settings


settings = Settings()


# ---------------------------------------------------------
# Streamlit page configuration
# ---------------------------------------------------------

st.set_page_config(
    page_title="IncidentIQ AI — Agentic Incident Analysis & Resolution Assistant",
    page_icon="🔍"
)

st.title("🔍 LogSage AI")
st.subheader("Agentic AI for Intelligent Error Analysis & Root Cause Diagnosis")


# ---------------------------------------------------------
# Initialize chat history
# ---------------------------------------------------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# ---------------------------------------------------------
# Display previous chat messages
# ---------------------------------------------------------

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        # Display user message
        if message["role"] == "user":
            st.markdown(message["content"])

        # Display assistant structured response
        elif message["role"] == "assistant":

            error_category = message.get(
                "error_category",
                "N/A"
            )

            probable_root_cause = message.get(
                "probable_root_cause",
                "N/A"
            )

            severity = message.get(
                "severity",
                "N/A"
            )

            recommended_fix = message.get(
                "recommended_fix",
                "N/A"
            )

            explanation_of_why = message.get(
                "explanation_of_why",
                "N/A"
            )

            st.markdown(
                f"**Error Category:** {error_category}"
            )

            st.markdown(
                f"**Probable Root Cause:** {probable_root_cause}"
            )

            st.markdown(
                f"**Severity:** {severity}"
            )

            st.markdown(
                f"**Recommended Fix:** {recommended_fix}"
            )

            st.markdown(
                f"**Explanation Of Why:** {explanation_of_why}"
            )


# ---------------------------------------------------------
# Chat input
# ---------------------------------------------------------

user_prompt = st.chat_input(
    "Paste your error log to start analysis..."
)


# ---------------------------------------------------------
# Process new user input
# ---------------------------------------------------------

if user_prompt:

    # Display the user message immediately
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Store the user message in session state
    st.session_state.chat_history.append(
        {
            "role": "user",
            "content": user_prompt
        }
    )


    # -----------------------------------------------------
    # Prepare clean API payload
    # -----------------------------------------------------

    payload = {
        "chat_history": [
            {
                "role": message["role"],
                "content": message["content"]
            }
            for message in st.session_state.chat_history
            if "content" in message
        ]
    }


    # -----------------------------------------------------
    # Call FastAPI backend
    # -----------------------------------------------------

    try:

        with st.spinner("Analyzing error log..."):

            response = requests.post(
                url=settings.CHAT_ENDPOINT_URL,
                json=payload,
                timeout=120
            )

            response.raise_for_status()

            response_json = response.json()


        # -------------------------------------------------
        # Extract structured API response
        # -------------------------------------------------

        error_category = response_json.get(
            "error_category",
            "N/A"
        )

        probable_root_cause = response_json.get(
            "probable_root_cause",
            "N/A"
        )

        severity = response_json.get(
            "severity",
            "N/A"
        )

        recommended_fix = response_json.get(
            "recommended_fix",
            "N/A"
        )

        explanation_of_why = response_json.get(
            "explanation_of_why",
            "N/A"
        )


    # -----------------------------------------------------
    # Handle HTTP/API errors
    # -----------------------------------------------------

    except requests.RequestException as e:

        st.error(
            f"Unable to communicate with the backend API: {e}"
        )

        error_category = "N/A"
        probable_root_cause = "N/A"
        severity = "N/A"
        recommended_fix = "N/A"
        explanation_of_why = "N/A"


    # -----------------------------------------------------
    # Handle unexpected errors
    # -----------------------------------------------------

    except Exception as e:

        st.error(
            f"Unexpected error while processing response: {e}"
        )

        error_category = "N/A"
        probable_root_cause = "N/A"
        severity = "N/A"
        recommended_fix = "N/A"
        explanation_of_why = "N/A"


    # -----------------------------------------------------
    # Store assistant response in chat history
    # -----------------------------------------------------

    assistant_message = {
        "role": "assistant",
        "content": (
            f"Error Category: {error_category}\n\n"
            f"Probable Root Cause: {probable_root_cause}\n\n"
            f"Severity: {severity}\n\n"
            f"Recommended Fix: {recommended_fix}\n\n"
            f"Explanation Of Why: {explanation_of_why}"
        ),
        "error_category": error_category,
        "probable_root_cause": probable_root_cause,
        "severity": severity,
        "recommended_fix": recommended_fix,
        "explanation_of_why": explanation_of_why
    }

    st.session_state.chat_history.append(
        assistant_message
    )


    # -----------------------------------------------------
    # Display assistant response
    # -----------------------------------------------------

    with st.chat_message("assistant"):

        st.markdown(
            f"**Error Category:** {error_category}"
        )

        st.markdown(
            f"**Probable Root Cause:** {probable_root_cause}"
        )

        st.markdown(
            f"**Severity:** {severity}"
        )

        st.markdown(
            f"**Recommended Fix:** {recommended_fix}"
        )

        st.markdown(
            f"**Explanation Of Why:** {explanation_of_why}"
        )