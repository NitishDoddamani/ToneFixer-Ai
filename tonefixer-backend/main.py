from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import requests, os, json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RewriteRequest(BaseModel):
    text: str
    tone: str


@app.post("/rewrite")
def rewrite_message(req: RewriteRequest):

    prompt = f"""
You are ToneFixer — an expert tone rewriting AI.

Rewrite the following message using the tone: {req.tone}
Message: "{req.text}"

Strict output rules:
- Do NOT include profanity or vulgarity
- Do NOT soften MESSAGE CONTENT incorrectly
- Preserve intent but NOT rude wording
- Do NOT add greetings
- Do NOT add extra info
- Do NOT add questions unless original implies one
- Do NOT add artificial politeness unless tone requires

Tone-specific guidelines:

Polite:
- Soft phrasing
- Respectful

Professional:
- Clear and precise
- Workplace appropriate

Corporate:
- Business-formal
- Respectful and neutral

Friendly:
- Warm and conversational

Assertive:
- CONFIDENT & DIRECT
- NO insults
- NO profanity
- NO emotional exaggeration
- Use straight-forward statements

Empathetic:
- Understanding and kind

Direct:
- Short and to the point
- No fluff

Formal:
- Grammatically strict
- Polite wording

Only return the rewritten sentence.
"""

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {os.getenv('GROQ_API_KEY')}"
    }

    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.15,
        "stream": True
    }

    def event_stream():
        with requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            json=payload,
            headers=headers,
            stream=True
        ) as r:
            for raw in r.iter_lines():
                if raw:
                    try:
                        line = raw.decode("utf-8").replace("data: ", "")
                        data = json.loads(line)
                        chunk = data["choices"][0]["delta"].get("content", "")
                        if chunk:
                            yield chunk
                    except:
                        pass

    return StreamingResponse(event_stream(), media_type="text/plain")
