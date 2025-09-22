# Transcript Analyzer (FastAPI + Groq)

A FastAPI service that analyzes call transcripts using Groq models.  
It generates a **summary** and **sentiment** (`positive`, `negative`, `neutral`) and saves results to `call_analysis.csv`.

---

## Requirements
- Python 3.10+
- Groq API key

Install dependencies:
```bash
pip install -r requirements.txt
````

---

## Setup

1. Create a `.env` file:

   ```
   GROQ_API_KEY=sk-yourkey
   ```
2. Run the server:

   ```bash
   python server.py
   ```

---

## Usage

POST a transcript to `/analyze_transcript`:

```bash
curl -X POST "http://127.0.0.1:8000/analyze_transcript" \
  -H "Content-Type: application/json" \
  -d '{"transcript": "Customer called about late delivery but happy with replacement."}'
```

### Example Response

```json
{
  "transcript": "Customer called about late delivery but happy with replacement.",
  "summary": "Customer reported a late delivery but was satisfied with the replacement.",
  "sentiment": "positive"
}
```

---

## Output

Results are appended to `call_analysis.csv` with columns:

```
Transcript,Summary,Sentiment
```

---


