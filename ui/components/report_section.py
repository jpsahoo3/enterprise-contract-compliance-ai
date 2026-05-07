# ui/components/report_section.py

import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8500"


def render_report_section(
    selected_file
):

    st.subheader("Executive Risk Report")

    if st.button(
        "Generate Executive Report"
    ):

        if not selected_file:
            st.warning(
                "Please upload a document first"
            )
            return

        with st.spinner(
            "Generating executive report..."
        ):

            payload = {
                "file_path": selected_file
            }

            response = requests.post(
                f"{BASE_URL}/report",
                json=payload
            )

            result = response.json()

            report = result["data"]["report"]

            st.markdown("## Executive Summary")

            st.write(report)