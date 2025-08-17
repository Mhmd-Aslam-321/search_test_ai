from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from models.search import search_inventory

app = FastAPI(title="Inventory Search Agent with LangChain + Gemini + FAISS")

# Allow CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # you can restrict to frontend domain later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "✅ Inventory Search API is running!"}

@app.get("/search")
def search(query: str = Query(..., description="Search query like 'wellhung-toiltet under 20000'")):
    results = search_inventory(query)
    return {
        "query": query,
        "count": len(results),
        "results": results
    }
