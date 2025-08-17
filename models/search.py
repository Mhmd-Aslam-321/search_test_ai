# models/search.py
from .vectorstore import vectorstore
from .parser import parse_query
from .inventory import InventoryItem

def search_inventory(user_query: str, top_k: int = 3):
    parsed = parse_query(user_query)
    keywords = " ".join(parsed.get("keywords", [user_query]))
    filters = parsed.get("filters", {})

    # FAISS similarity search
    results = vectorstore.similarity_search(keywords, k=top_k)

    # Apply filters
    filtered = []
    for res in results:
        item = InventoryItem(**res.metadata)
        if filters.get("min_price") and item.rate < filters["min_price"]:
            continue
        if filters.get("max_price") and item.rate > filters["max_price"]:
            continue
        if filters.get("category") and filters["category"].lower() not in item.group_name.lower():
            continue
        filtered.append(item.dict())

    return filtered
