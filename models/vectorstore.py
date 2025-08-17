# models/vectorstore.py
import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.schema import Document
from .inventory import inventory
from dotenv import load_dotenv


load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", None)

# Gemini embeddings
embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001", google_api_key=GEMINI_API_KEY)

# Build documents for indexing
docs = []
for item in inventory:
    searchable_text = f"""
    Name: {item.name}
    Description: {item.description}
    Group: {item.group_name}
    Vendor: {item.vendor_name}
    Purchase Description: {item.purchase_description}
    SKU: {item.sku}
    Rate: {item.rate}
    """
    docs.append(Document(page_content=searchable_text, metadata=item.dict()))

# Create FAISS index
vectorstore = FAISS.from_documents(docs, embeddings)
