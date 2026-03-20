
import streamlit as st
from llm_converter import convert_code

# 🎨 Page config
st.set_page_config(page_title="Legacy Code Modernizer", page_icon="🚀", layout="centered")

# 🎨 Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #0E1117;
    }
    textarea {
        border-radius: 10px !important;
    }
    .stButton>button {
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 16px;
        background-color: #4CAF50;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# 🚀 Header
st.markdown("## 🚀 Legacy Code Modernizer")
st.caption("Clean, optimize and improve your code without changing its language")

# 📥 Input
with st.container():
    st.markdown("### 📥 Paste Your Code")
    code = st.text_area("", height=250, placeholder="Paste your code here...")

# 🔘 Button
if st.button("⚡ Modernize Code"):

    if code.strip() == "":
        st.warning("⚠️ Please enter your code!")
    else:
        with st.spinner("⏳ Modernizing your code..."):

            # Step 1: Use input directly (no conversion)
            cleaned = code

            # Step 2: LLM cleaning
            modern_code = convert_code(cleaned)

            # Output
            st.markdown("### ✨ Modernized Code")
            st.code(modern_code)

        st.success("🎉 Code Modernization Complete!")

        # 📥 Download option
        st.download_button(
            "⬇ Download Code",
            modern_code,
            file_name="modernized_code.txt"
        )