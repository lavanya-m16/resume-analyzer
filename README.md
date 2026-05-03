Overview
The Smart Resume Analyzer is a Streamlit-based web application that compares a candidate’s resume with a job description using NLP techniques. It extracts text from PDF resumes, converts text into embeddings, and calculates similarity to evaluate how well the resume matches the job role.
Upload resume in PDF format
* Paste job description
* Extracts text from resume automatically
* Converts text into embeddings using Sentence Transformers
* Calculates similarity score using cosine similarity
* Displays match percentage between resume and job description
---Tech Stack---
Python
Streamlit
PyPDF2
SentenceTransformers
Scikit-learn
NumPy
