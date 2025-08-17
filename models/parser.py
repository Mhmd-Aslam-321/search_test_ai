import os
import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",   # free tier friendly
    google_api_key=os.getenv("GEMINI_API_KEY")
)

def parse_query(user_query: str):
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a query parser. 
        Extract keywords and filters from the user query. 
        Filters: min_price, max_price, category. 
        Respond ONLY in valid JSON like:
        {{
            "keywords": ["toilet"],
            "filters": {{"max_price": 20000, "category": "Sanitaryware"}}
        }}"""),
        ("human", "{query}")
    ])

    chain = prompt | llm
    response = chain.invoke({"query": user_query})

    raw_output = response.content.strip()

    # 🛠 Clean JSON (remove markdown fences if Gemini adds them)
    if raw_output.startswith("```"):
        raw_output = raw_output.strip("`")
        raw_output = raw_output.split("json\n")[-1] if "json" in raw_output else raw_output

    try:
        parsed = json.loads(raw_output)
    except Exception as e:
        print("❌ JSON parse failed, fallback:", e)
        parsed = {"keywords": [user_query], "filters": {}}

    print("✅ Parsed Query:", parsed)
    return parsed
