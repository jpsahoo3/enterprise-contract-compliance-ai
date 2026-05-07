# ui/components/chat_section.py

import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8500"


def render_chat_section(selected_file):
    """
    Enterprise Contract Q&A Section
    """

    # =====================================================
    # HEADER
    # =====================================================

    st.subheader("Contract Q&A")

    st.markdown(
        """
Ask grounded questions from uploaded legal documents.

### Example Questions
- Show indemnity clause
- What are the termination conditions?
- Summarize confidentiality obligations
- Identify vendor liabilities
- Show payment obligations
"""
    )

    # =====================================================
    # QUESTION INPUT
    # =====================================================

    user_question = st.text_input(
        "Ask a question about the uploaded contract",
        placeholder="Example: Show indemnity clause"
    )

    # =====================================================
    # BUTTON
    # =====================================================

    generate_clicked = st.button(
        "Generate Answer",
        use_container_width=True
    )

    # =====================================================
    # BUTTON ACTION
    # =====================================================

    if generate_clicked:

        # ---------------------------------------------
        # FILE VALIDATION
        # ---------------------------------------------

        if not selected_file:

            st.warning(
                "Please upload a document first."
            )

            return

        # ---------------------------------------------
        # QUESTION VALIDATION
        # ---------------------------------------------

        if not user_question.strip():

            st.warning(
                "Please enter a valid question."
            )

            return

        # ---------------------------------------------
        # PROCESSING
        # ---------------------------------------------

        with st.spinner(
            "Analyzing contract using enterprise RAG pipeline..."
        ):

            try:

                payload = {
                    "file_path": selected_file,
                    "question": user_question
                }

                response = requests.post(
                    f"{BASE_URL}/ask",
                    json=payload,
                    timeout=300
                )

                # ---------------------------------------------
                # API ERROR
                # ---------------------------------------------

                if response.status_code != 200:

                    st.error(
                        f"Backend API Error: {response.status_code}"
                    )

                    st.code(
                        response.text
                    )

                    return

                result = response.json()

                # ---------------------------------------------
                # EXTRACT RESPONSE
                # ---------------------------------------------

                response_text = (
                    result
                    .get("data", {})
                    .get(
                        "response",
                        "No response generated."
                    )
                )

                # ---------------------------------------------
                # SUCCESS MESSAGE
                # ---------------------------------------------

                st.success(
                    "Analysis completed successfully"
                )

                # =====================================================
                # RESPONSE SECTION
                # =====================================================

                st.markdown("---")

                st.markdown(
                    """
<h2 style="
    color:#111827;
    margin-top:10px;
">
AI Response
</h2>
                    """,
                    unsafe_allow_html=True
                )

                # ---------------------------------------------
                # RESPONSE CARD
                # ---------------------------------------------

                st.markdown(
                    f"""
<div style="
    background-color:white;
    padding:25px;
    border-radius:12px;
    border:1px solid #d1d5db;
    box-shadow:0px 2px 10px rgba(0,0,0,0.08);
    margin-top:15px;
    margin-bottom:20px;
">

<div style="
    color:#111827;
    font-size:16px;
    line-height:1.8;
    white-space:pre-wrap;
">
{response_text}
</div>

</div>
                    """,
                    unsafe_allow_html=True
                )

            # =====================================================
            # CONNECTION ERROR
            # =====================================================

            except requests.exceptions.ConnectionError:

                st.error(
                    "Unable to connect to backend API.\n\n"
                    "Please ensure FastAPI server is running."
                )

            # =====================================================
            # TIMEOUT ERROR
            # =====================================================

            except requests.exceptions.Timeout:

                st.error(
                    "Request timed out.\n\n"
                    "Large documents may require additional processing time."
                )

            # =====================================================
            # GENERIC ERROR
            # =====================================================

            except Exception as e:

                st.error(
                    f"Unexpected error occurred:\n\n{str(e)}"
                )