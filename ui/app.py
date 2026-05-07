# ui/app.py

import streamlit as st

from components.upload_section import (
    render_upload_section
)

from components.chat_section import (
    render_chat_section
)

from components.compliance_section import (
    render_compliance_section
)

from components.report_section import (
    render_report_section
)

# ============================================
# PAGE CONFIG
# ============================================

st.set_page_config(
    page_title="Enterprise Contract Compliance Assistant",
    layout="wide"
)

# ============================================
# LOAD CSS
# ============================================

with open(
    "ui/styles/custom.css"
) as css_file:

    st.markdown(
        f"<style>{css_file.read()}</style>",
        unsafe_allow_html=True
    )

# ============================================
# HEADER
# ============================================

st.title(
    "Enterprise Contract Compliance & Risk Analysis Assistant"
)

st.markdown(
    """
AI-powered enterprise legal document intelligence platform
"""
)

# ============================================
# FILE UPLOAD
# ============================================

uploaded_files = render_upload_section()

selected_file = None

if uploaded_files:

    selected_file = uploaded_files[0]

    st.sidebar.success(
        f"Selected File: {selected_file}"
    )

# ============================================
# MAIN TABS
# ============================================

tab1, tab2, tab3 = st.tabs([
    "Contract Q&A",
    "Compliance Analysis",
    "Executive Report"
])

# ============================================
# TAB 1
# ============================================

with tab1:
    render_chat_section(
        selected_file
    )

# ============================================
# TAB 2
# ============================================

with tab2:
    render_compliance_section(
        selected_file
    )

# ============================================
# TAB 3
# ============================================

with tab3:
    render_report_section(
        selected_file
    )