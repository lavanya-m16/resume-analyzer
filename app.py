import streamlit as st
from utils import extract_text, text_clean, get_embedding, get_similarity

st.title("📄 Smart Resume Analyzer (NLP Project)")

# Upload resume
resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# Job description input
job_desc = st.text_area("Paste Job Description")

# Run only when both inputs are present
if resume_file is not None and job_desc:

    st.success("✅ File uploaded successfully")

    # Extract text from PDF
    resume_text = extract_text(resume_file)

    # Debug (optional)
    # st.write(resume_text)

    # Check extraction
    if resume_text is None or resume_text.strip() == "":
        st.error("❌ Could not extract text from resume PDF. Try another file.")
    else:
        # Clean text
        resume_text = text_clean(resume_text)
        job_desc = text_clean(job_desc)

        # Get embeddings
        res_emb = get_embedding(resume_text)
        jd_emb = get_embedding(job_desc)

        # Similarity score
        score = get_similarity(res_emb, jd_emb)

        st.subheader("📊 Matching Score")
        st.write(f"Similarity: {round(score * 100, 2)} %")