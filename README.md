# ሀሆን (HAHON) — የአማርኛ ቋንቋ ማቀነባበሪያና ፍለጋ አልጎሪዝም
### ሀ ገር ሀ ሳቡ ይሄን ይህን ይሆን መማርን መማር (Amharic NLP Search Engine)

**ሀሆን (HAHON)** በፓይተን (`FastAPI`) እና በአማርኛ የስነ-ልሳን ሕጎች ላይ ተመሥርቶ የተሠራ የፍለጋና የጽሑፍ ትንተና አገልግሎት ነው።

## ዋና ዋና ባሕርያት (Key Features)
- **የሞክሼ ፊደላት ማመሳሰል (Homophone Normalization):** ተመሳሳይ ድምፅ ያላቸውን ፊደላት  ከፍለጋ በፊት ወደ ስድር መደበኛ ቅርጽ ይቀይራል (መሪና ተከታይ ባዶ ክፍተቶችን በማጽዳት)።
- **ፈጣን የኤፒአይ አገልግሎት (FastAPI):** በ`POST /login` (ወይም `POST /token`) የይለፍ ፈቃድ ሰጥቶ በ`GET /search?q=...` የአማርኛ ፍለጋ ምላሽ ይሰጣል።
- **የጽሑፍ ትንተና:** ረዣዥም ታሪካዊ፣ ፍልስፍናዊና ትምህርታዊ የአማርኛ ሰነዶችን ለመተንተን የተዘጋጀ።

## በኮምፒውተር ላይ ለማስነሳት (Installation & Setup)
```bash
git clone https://github.com
cd amharic-nlp-search-engine
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
pip install -r requirements.txt
uvicorn main:app --reload
```

ሰርቨሩ ከተነሳ በኋላ http://127.0.0
(http://127.0.0) ላይ የAPI ሰነዱን መመልከት ይቻላል።

## የAPI ምላሽ ምሳሌ (JSON)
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

## የፈጠራው ባለቤት (Author)
- **ስም:** አብዱልከሪም ሙሳ አህመድ (Abdulkerim Mussa Ahmed)
- **አድራሻ:** ቢሾፍቱ፣ ኢትዮጵያ (Bishoftu, Ethiopia)
- **GitHub:** `@abdulkerim27`
- **ዓመተ ምሕረት:** 2026 G.C.

## የባለቤትነት መብት እና ፈቃድ (License)
**Copyright © 2026 Abdulkerim Mussa Ahmed. All rights reserved.**
ይህ ሶፍትዌር እና አልጎሪዝም የግል የፈጠራ ሥራ (Proprietary Software) በመሆኑ፣ የባለቤቱ ይፋዊ የጽሑፍ ፈቃድ ሳይኖር ሙሉውንም ሆነ ከፊል የኮድ መዋቅሩን መቅዳት፣ ማሻሻል፣ ለሌላ ምርት መጠቀም ወይም ለንግድ ማዋል አይፈቀድም።
