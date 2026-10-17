import sqlite3
from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel
from amharicNLP import AmharicNormalizer, AmharicWordTokenizer

app = FastAPI(
    title="ሀገር ሀ ሳቡ ይሄን ይህን ይሆን መማርን መማር (ሀሆን)",
    description="በአማርኛ ጽሑፎች ላይ መረጃ የሚመዘግብ እና ትክክለኛ ፍለጋ የሚያካሂድ ኤፒአይ",
    version="2.0.0",
    contact={
        "name": "አብዱልከሪም ሙሳ",
        "email": "abdulkerim@example.com"
    }
)

# የNLP መሣሪያዎችን ማዘጋጀት
normalizer = AmharicNormalizer()
tokenizer = AmharicWordTokenizer()

# 1. የSQLite ዳታቤዝ መፍጠር እና ማገናኘት
DB_NAME = "amharic_search.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    # መረጃዎች የሚቀመጡበትን ጠረጴዛ (Table) መፍጠር
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# መተግበሪያው ሲነሳ ዳታቤዙን ያዘጋጃል
init_db()

# 2. ለዳታ መቀበያ የሚሆን የፒዳንቲክ (Pydantic) ፎርማት
class DocumentCreate(BaseModel):
    text: str

# 3. አዲስ የአማርኛ ጽሑፍ መመዝገቢያ ኤፒአይ (POST Endpoint)
@app.post("/documents/", tags=["የመረጃ ምዝገባ"], status_code=201)
def create_document(doc: DocumentCreate):
    if not doc.text.strip():
        raise HTTPException(status_code=400, detail="ጽሑፉ ባዶ መሆን አይችልም")
        
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO documents (text) VALUES (?)", (doc.text,))
    conn.commit()
    conn.close()
    
    return {"message": "ጽሑፉ በተሳካ ሁኔታ በዳታቤዝ ውስጥ ተመዝግቧል", "የተመዘገበው_ጽሑፍ": doc.text}

# 4. በዳታቤዝ ውስጥ የተመዘገቡትን መረጃዎች መፈለጊያ ኤፒአይ (GET Endpoint)
@app.get("/search/", tags=["የአማርኛ ፍለጋ"])
def search_amharic(q: str = Query(..., description="ሊፈልጉት የፈለጉትን ቃል እዚህ ያስገቡ")):
    # የተጠቃሚውን ፍለጋ ማስተካከል (Normalize)
    normalized_query = normalizer.normalize(q)
    query_tokens = tokenizer.tokenize(normalized_query)
    
    # ከዳታቤዝ ውስጥ ያሉትን ሁሉንም መረጃዎች ማምጣት
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, text FROM documents")
    rows = cursor.fetchall()
    conn.close()
    
    results = []
    
    # በዳታቤዝ ውስጥ ያሉትን ጽሑፎች አንድ በአንድ መፈተሽ
    for row in rows:
        doc_id, doc_text = row
        normalized_doc_text = normalizer.normalize(doc_text)
        
        # የፈለግነው ቃል በጽሑፉ ውስጥ ከተገኘ ወደ ውጤት ዝርዝር ውስጥ ጨምር
        for token in query_tokens:
            if token in normalized_doc_text:
                results.append({"id": doc_id, "text": doc_text})
                break # አንድ ቃል ከተገኘ ወደ ቀጣዩ ጽሑፍ ይሻገራል
                
    return {
        "የተፈለገው_ቃል": q,
        "የተስተካከለ_ቃል": normalized_query,
        "የተገኙ_ውጤቶች_ብዛት": len(results),
        "ውጤት": results
    }

@app.get("/", tags=["ዋና ገጽ"])
def home():
    return {"የፕሮጀክቱ ርዕስ": "ሀገር ሀ ሳቡ ይሄን ይህን ይሆን መማርን መማር (ሀሆን)", "አልሚ": "አብዱልከሪም ሙሳ"}
