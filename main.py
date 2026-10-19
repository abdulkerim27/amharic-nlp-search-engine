import sqlite3
import uvicorn
import jwt
from datetime import datetime, timedelta
from fastapi import FastAPI, Query, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel
from passlib.context import CryptContext
from amharicNLP import AmharicNormalizer, AmharicWordTokenizer

app = FastAPI(
    title="ሀገር ሀ ሳቡ ይሄን ይህን ይሆን መማርን መማር (ሀሆን)",
    description="የአማርኛ ቃልን ወደ አረፍተ-ነገር በመቀየር የማሰላሰያ ዘዴን የሚያዳብር ፍልስፍናዊ አልጎሪዝም",
    version="9.0.0",
    contact={"name": "አብዱልከሪም ሙሳ"}
)

SECRET_KEY = "abdulkerim_philosophical_secret_key_2026"
ALGORITHM = "HS256"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

normalizer = AmharicNormalizer()
tokenizer = AmharicWordTokenizer()
DB_NAME = "amharic_meditation.db"

# ዳታቤዝ አወቃቀር
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    # የተጠቃሚዎች ጠረጴዛ
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            hashed_password TEXT NOT NULL
        )
    """)
    # የማሰላሰያ እና የቃላት ማረቢያ ጠረጴዛ
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS meditations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            raw_word TEXT NOT NULL,
            split_word TEXT NOT NULL,
            expanded_sentence TEXT NOT NULL,
            reflection_type TEXT NOT NULL
        )
    """)
    
    # መሰረታዊ ፍልስፍናዊ እሴቶችን በራስ-ሰር መጋብ (ባዶ ከሆነ)
    cursor.execute("SELECT COUNT(*) FROM meditations")
    if cursor.fetchone()[0] == 0:
        values = [
            ("ሀገር", "ሀ ገር", "ሀገር ወደ ሀ ገር ሲቀየር፣ የማስተዋልና የመረጋጋት አቅም ያድጋል፤ መማርን በመማር ይረቃል ያረቃል።", "ተፈጥሯዊ ማህበረሰብ"),
            ("ሀሳብ", "ሀ ሳቡ", "ሀሳብ ወደ ሀ ሳቡ ሲያደላ፣ ምክንያትንና ስሜትን እየገራ የተፈጥሮን እሴት ያጠራል።", "የማሰላሰያ ዘዴ"),
            ("ሁኔታ", "ሁን የት አሁን", "ሁኔታን በ ሁን የት አሁን መነፅር ማየት፣ መሰረታዊ የማስተዋል ህልውናን ያረጋጋል።", "ጥልቅ ልህቀት")
        ]
        cursor.executemany("INSERT INTO meditations (raw_word, split_word, expanded_sentence, reflection_type) VALUES (?, ?, ?, ?)", values)
        
    conn.commit()
    conn.close()

init_db()

class UserRegister(BaseModel):
    username: str
    password: str

# የደህንነት እገዛዎች
def hash_password(password: str): return pwd_context.hash(password)
def verify_password(plain, hashed): return pwd_context.verify(plain, hashed)

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload.get("sub")
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="የመታወቂያ ስህተት")

# 1. አካውንት መፍጠሪያ
@app.post("/register/", tags=["የተጠቃሚዎች ደህንነት"])
def register_user(user: UserRegister):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users (username, hashed_password) VALUES (?, ?)", (user.username, hash_password(user.password)))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        raise HTTPException(status_code=400, detail="ይህ ስም ተይዟል")
    conn.close()
    return {"message": f"ተጠቃሚ {user.username} ተመዝግቧል"}

# 2. መግቢያ (Token)
@app.post("/token", tags=["የተጠቃሚዎች ደህንነት"])
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT hashed_password FROM users WHERE username = ?", (form_data.username,))
    row = cursor.fetchone()
    conn.close()
    if not row or not verify_password(form_data.password, row[0]):
        raise HTTPException(status_code=400, detail="የተሳሳተ ስም ወይም የይለፍ ቃል")
    token = jwt.encode({"sub": form_data.username, "exp": datetime.utcnow() + timedelta(minutes=30)}, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": token, "token_type": "bearer"}

# 3. 🌟 ዋናው አልጎሪዝም፦ ቃላትን ወደ አረፍተ-ነገሮች ማሳደጊያ (Reflection Engine)
@app.get("/reflect/", tags=["የሀሆን ማሰላሰያ ሞተር"])
def reflect_and_expand(ቃል: str = Query(..., description="ለማሰላሰል የፈለጉትን ቃል ያስገቡ (ለምሳሌ፡ ሀገር፣ ሀሳብ)")):
    # የፊደል አጻጻፍን ማስተካከል (ሀ/ሐ)
    normalized_word = normalizer.normalize(ቃል)
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    # በዳታቤዝ ውስጥ የተሰነጠቀውንና የረባውን ሐሳብ መፈለግ
    cursor.execute("SELECT split_word, expanded_sentence, reflection_type FROM meditations WHERE raw_word LIKE ?", (f"%{normalized_word}%",))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return {
            "የገባው_ቃል": ቃል,
            "የተስተካከለ_ቃል": normalized_word,
            "የቃላት_ስንጠቃ": row[0],
            "የማሰላሰያ_አረፍተ_ነገር": row[1],
            "የእሴት_ዓይነት": row[2],
            "መልዕክት": "ቃላቱ ወደ አረፍተ-ነገሮች ወሰድ ተደርገው ረብተዋል፤ አርቅቀው ያስተውሉ ።"
        }
    else:
        # በዳታቤዝ ውስጥ ለሌሉ አዳዲስ ቃላት በደካማ ሁኔታ በራስ-ሰር የሚያረባ ህግ (Fallback Rule)
        fallback_split = f"{normalized_word[0]} {normalized_word[1:]}" if len(normalized_word) > 1 else normalized_word
        return {
            "የገባው_ቃል": ቃል,
            "የተስተካከለ_ቃል": normalized_word,
            "የቃላት_ስንጠቃ": fallback_split,
            "የማሰላሰያ_አረፍተ_ነገር": f"{normalized_word} በትውፊት እየረባ፣ እያራባ፣ እየገራ ተፈጥሯዊ ስሜቱን ይፈልጋል ።",
            "የእሴት_ዓይነት": "አዲስ ንድፈ-ሐሳብ",
            "መልዕክት": "አዲስ የማሰላሰያ ቃል ተገኝቷል ።"
        }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=False, ws="none")
