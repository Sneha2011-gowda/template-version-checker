import streamlit as st
from checker import extract_template_id, check_version
import os

st.set_page_config(page_title="Template Version Checker", page_icon="📄")
st.title("📄 Template Version Control for Engineers")
st.write("Upload a Word or PDF document to check if you're using the latest company template.")

uploaded_file = st.file_uploader("Choose a.docx or.pdf file", type=['docx', 'pdf'])

if uploaded_file is not None:
    file_path = "temp_file." + uploaded_file.name.split('.')[-1]
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    with st.spinner('Scanning document...'):
        template_id = extract_template_id(file_path)

    os.remove(file_path)

    if template_id:
        st.success(f"Found Template ID: `{template_id}`")
        result = check_version(template_id)
        if result["status"] == "OK":
            st.success(result["msg"])
        elif result["status"] == "OLD":
            st.error(result["msg"])
            st.button("Download Latest Template")
        else:
            st.warning(result["msg"])
    else:
        st.error("❌ Could not find Template ID in document header/footer")