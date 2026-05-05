import streamlit as st
from scraper import scrape_google
from ai_summarizer import summarize_text
from report_generator import create_docx, create_pdf

st.set_page_config(page_title="AI Research Assistant", page_icon="🔍", layout="centered")

st.title("🔍 AI Research Assistant")
st.markdown("Enter any topic → AI searches the web → Generates a professional report")

topic = st.text_input("📌 Enter your research topic", placeholder="e.g. Artificial Intelligence in Healthcare")
file_type = st.selectbox("📄 Select report format", ["DOCX", "PDF"])

if st.button("🚀 Generate Report"):
    if topic.strip() == "":
        st.warning("⚠️ Please enter a topic!")
    else:
        with st.spinner("🔎 Searching and researching... Please wait"):

           
            raw_data = scrape_google(topic)

            if not raw_data or "No useful content" in raw_data:
                st.error("❌ Failed to fetch content. Try another topic.")
                st.stop()

            
            summary = summarize_text(raw_data, topic)

            if summary.startswith("Error"):
                st.error("❌ AI failed to generate summary")
                st.write(summary)
                st.stop()

           
            if file_type == "DOCX":
                file = create_docx(summary, topic)
            else:
                file = create_pdf(summary, topic)

        st.success("✅ Report Generated!")

        st.subheader("📋 Preview:")
        st.markdown(summary)

        
        mime = "application/vnd.openxmlformats-officedocument.wordprocessingml.document" if file_type == "DOCX" else "application/pdf"
        with open(file, "rb") as f:
            st.download_button(
                label="⬇️ Download Report",
                data=f,
                file_name=file,
                mime=mime
            )