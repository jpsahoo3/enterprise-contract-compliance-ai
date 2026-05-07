# ui/components/compliance_section.py

import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8500"


def render_compliance_section(
    selected_file
):

    st.subheader("Compliance Risk Analysis")

    if st.button("Run Compliance Check"):

        if not selected_file:
            st.warning(
                "Please upload a document first"
            )
            return

        with st.spinner(
            "Running compliance analysis..."
        ):

            payload = {
                "file_path": selected_file
            }

            response = requests.post(
                f"{BASE_URL}/compliance-check",
                json=payload
            )

            result = response.json()

            risks = result["data"]["detected_risks"]

            missing_sections = result["data"]["missing_sections"]

            st.markdown("## Detected Risks")

            if risks:

                for risk in risks:

                    with st.expander(
                        f"Risk: {risk['risk_keyword']}"
                    ):

                        st.write(
                            f"Source: {risk['source']}"
                        )

                        st.write(
                            f"Page: {risk['page']}"
                        )

                        st.write(
                            risk["snippet"]
                        )

            else:
                st.success(
                    "No major risks detected"
                )

            st.markdown("## Missing Compliance Sections")

            if missing_sections:

                for section in missing_sections:
                    st.warning(section)

            else:
                st.success(
                    "No missing compliance sections"
                )