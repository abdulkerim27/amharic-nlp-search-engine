# ሀሆን (HAHON) — የአማርኛ ቋንቋ ማቀነባበሪያና ፍለጋ አልጎሪዝም
### Amharic NLP Search Engine

[![Python](https://shields.io)](https://python.org)
[![FastAPI](https://shields.io)](https://tiangolo.com)
[![License](https://shields.io)](#️-የባለቤትነት-መብት-እና-ላይሰንስ-license)

**ሀሆን (ሀገር ሀሳቡ ይሄን ይሆን መማርን መማር)** በፓይተን (**FastAPI**) እና በሳይንሳዊ የአማርኛ የቋንቋ ሕጎች (**Amharic NLP**) ላይ ተመስርቶ የተሠራ ዘመናዊ የፍለጋ አልጎሪዝም (Search Engine) ነው።

---

## 📌 ስለ አልጎሪዝሙ መግለጫ (Overview)
ይህ ሲስተም ተጠቃሚዎች በአማርኛ ቋንቋ መረጃ ሲፈልጉ የሚፈጠሩ የፊደል አጻጻፍ ልዩነቶችን እና ግድፈቶችን በራሱ በማስተካከል፣ ከዳታቤዝ ውስጥ ትክክለኛውን ትርጉምና መረጃ ፈልጎ ማውጣት የሚችል የፈጠራ ሥራ ነው።

### ዋና ዋና ባሕርያት (Key Features)
* **የሞክሼ ፊደላት ማስተካከያ (Homophone Normalization):** ተመሳሳይ ድምፅ ያላቸውን የአማርኛ ፊደላት (ለምሳሌ፡ `ሀ፣ ሐ፣ ኀ` / `ሰ፣ ሠ` / `አ፣ ዐ` / `ጸ፣ ፀ`) በራሱ በማመሳሰል ትክክለኛውን የፍለጋ ውጤት ያቀርባል።
* **ፈጣን የኤፒአይ አገልግሎት (High-Performance API):** በ **FastAPI** የተገነባ በመሆኑ ፈጣን እና ቀልጣፋ ምላሽ ይሰጣል።
* **የተጠቃሚ ደኅንነት (User Authentication):** በ `main.py` ውስጥ የተካተተ የመለያና የደኅንነት ማረጋገጫ ሥርዓት አለው።
* **የጽሑፍ ትንተና (Amharic Text Processing):** ረዣዥም የአማርኛ ጽሑፎችንና ታሪካዊ/ፍልስፍናዊ ሰነዶችን በብቃት የመተንተን አቅም አለው።

---

## 🛠️ የተገነባባቸው ቴክኖሎጂዎች (Tech Stack)
* **Language:** Python 3.x
* **Framework:** FastAPI
* **NLP Engine:** Custom Amharic Linguistic Rules (`amharicNLP`)
* **Deployment:** Procfile-ready (ለ Cloud Hosting የተዘጋጀ)

---

## 🚀 ፕሮጀክቱን በኮምፒውተር ላይ ለማስነሳት (Installation & Setup)

ይህንን ፕሮጀክት በራስዎ ኮምፒውተር (Local Machine) ላይ ለማስኬድ የሚከተሉትን ደረጃዎች ይከተሉ፦

1. **ሪፖዚቶሪውን ይቅዱ (Clone the repository):**
   ```bash
   git clone https://github.com
   cd amharic-nlp-search-engine
   ```

2. **ቨርቹዋል ኢንቫይሮመንት ይፍጠሩ (Create Virtual Environment):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # ለ Linux/Mac
   venv\Scripts\activate     # ለ Windows
   ```

3. **አስፈላጊ ፓኬጆችን ይጫኑ (Install Dependencies):**
   ```bash
   pip install fastapi uvicorn
   # ሌሎች በ requirements.txt ውስጥ ያሉ ፓኬጆች ካሉ፦
   # pip install -r requirements.txt
   ```

4. **ሰርቨሩን ያስነሱ (Run the Server):**
   ```bash
   uvicorn main:app --reload
   ```
   ሰርቨሩ ከተነሳ በኋላ በብራውዘርዎ `http://127.0.0` ላይ በመግባት የAPI ሰነዱን (Swagger UI) መመልከት ይችላሉ።

---

## 📡 የAPI አጠቃቀም ምሳሌዎች (API Endpoints)

### 1. የተጠቃሚ መለያ ማረጋገጫ (Authentication)
ወደ ፍለጋ ሲስተሙ ለመግባት በመጀመሪያ የይለፍ ፈቃድ (Token) ማግኘት ያስፈልጋል፦
* **Endpoint:** `POST /login` (ወይም `POST /token`)

### 2. የአማርኛ ፍለጋ (Amharic Search Endpoint)
ተጠቃሚው ሞክሼ ፊደላትን አቀያይሮ ቢጽፍም አልጎሪዝሙ አስተካክሎ ውጤቱን ያመጣል፦

* **Endpoint:** `GET /search`
* **Query Parameter:** `q` (የሚፈለገው ቃል ወይም ሐረግ)

**የጥያቄ ምሳሌ (Request Example):**
```bash
curl -X 'GET' \
  'http://127.0.0' \
  -H 'Authorization: Bearer <YOUR_ACCESS_TOKEN>'
```
*(ማሳሰቢያ፡ ተጠቃሚው `ሐገር ሠላም` ወይም `ኀገር ሰላም` ብሎ ቢጽፍም ተመሳሳይ ውጤት ያገኛል።)*

**የምላሽ ምሳሌ (Response Example - JSON):**
```json
{
  "status": "success",
  "original_query": "ሐገር ሠላም",
  "normalized_query": "ሀገር ሰላም",
  "total_results": 1,
  "results": [
    {
      "id": 1,
      "title": "ጥንታዊ የኢትዮጵያ የሰላም ጥበቃ ታሪክ",
      "snippet": "...በኢትዮጵያ ታሪክ ጽሑፍ በበሃ ድንጋይ ተጠቅሞ..."
    }
  ]
}
```

---

## 👤 የፈጠራው ባለቤት (Author)
* **ስም:** አብዱልከሪም ሙሳ (Abdulkerim Musa)
* **GitHub:** [@abdulkerim27](https://github.com)
* **ዓመተ ምሕረት:** 2026 G.C.
* **ሀገር:** ኢትዮጵያ (Ethiopia) 🇪🇹

---

## ⚖️ የባለቤትነት መብት እና ላይሰንስ (License)

**Copyright © 2026 Abdulkerim Musa. All rights reserved.**

ይህ ሶፍትዌር እና አልጎሪዝም የግል የፈጠራ ሥራ (**Proprietary Software**) በመሆኑ፣ የባለቤቱ ይፋዊ የጽሑፍ ፈቃድ ሳይኖር ሙሉውንም ሆነ ከፊል የኮድ መዋቅሩን መቅዳት፣ ማሻሻል፣ ለሌላ ምርት መጠቀም ወይም ለንግድ ማዋል በሕግ ያስቀጣል።
