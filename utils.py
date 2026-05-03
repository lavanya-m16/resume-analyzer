from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import PyPDF2

# Load model once
model = SentenceTransformer('all-MiniLM-L6-v2')

# Extract text from PDF
def extract_text(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""

    for page in pdf_reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text

    return text

# Simple text cleaning
def text_clean(text):
    if text:
        return text.replace("\n", " ").strip()
    return ""

# Get embeddings
def get_embedding(text):
    if text is None or text.strip() == "":
        return None
    return model.encode(text)

# Similarity score
def get_similarity(resume_emb, jd_emb):
    if resume_emb is None or jd_emb is None:
        return 0
    return cosine_similarity([resume_emb], [jd_emb])[0][0]