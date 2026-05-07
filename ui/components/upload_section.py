# ui/components/upload_section.py

import os
import streamlit as st

UPLOAD_DIR = "ui/uploaded_docs"


def render_upload_section():

    st.sidebar.header("Upload Documents")

    uploaded_files = st.sidebar.file_uploader(
        "Upload Contracts / NDAs / Policies",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    saved_files = []

    if uploaded_files:

        if not os.path.exists(UPLOAD_DIR):
            os.makedirs(UPLOAD_DIR)

        for uploaded_file in uploaded_files:

            save_path = os.path.join(
                UPLOAD_DIR,
                uploaded_file.name
            )

            with open(save_path, "wb") as f:
                f.write(uploaded_file.read())

            saved_files.append(save_path)

        st.sidebar.success(
            f"{len(saved_files)} file(s) uploaded successfully"
        )

    return saved_files