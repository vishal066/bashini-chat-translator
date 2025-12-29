import http.client
import json
import ssl
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Bhashini Chat Translator API")

class TranslateRequest(BaseModel):
    text: str
    source_lang: str = "te"
    target_lang: str = "en"

class TranslateResponse(BaseModel):
    original: str
    translated: str
    source_lang: str
    target_lang: str

def bhashini_translate(text: str, source_lang: str, target_lang: str) -> str:
    context = ssl._create_unverified_context()
    conn = http.client.HTTPSConnection("dhruva-api.bhashini.gov.in", context=context)
    
    payload = {
        "pipelineTasks": [{
            "taskType": "translation",
            "config": {
                "language": {"sourceLanguage": source_lang, "targetLanguage": target_lang},
                "serviceId": "bhashini/iiith/nmt-all"
            }
        }],
        "inputData": {"input": [{"source": text}]}
    }
    
    headers = {
        'Accept': '*/*',
        'User-Agent': 'ChatAPI/1.0',
        'Authorization': 'ZmavGjaRb_YX5fsrpj1faJGAypiJEj8jaUB8VjS2X43kyuf0hMAQm4cAIfGneJsT',
        'Content-Type': 'application/json'
    }
    
    conn.request("POST", "/services/inference/pipeline", json.dumps(payload), headers)
    res = conn.getresponse()
    data = json.loads(res.read().decode("utf-8"))
    
    # ✅ CORRECT PATH from your response
    translated = data["pipelineResponse"][0]["output"][0]["target"]
    return translated

@app.post("/translate", response_model=TranslateResponse)
async def translate(req: TranslateRequest):
    translated = bhashini_translate(req.text, req.source_lang, req.target_lang)
    return TranslateResponse(
        original=req.text,
        translated=translated,
        source_lang=req.source_lang,
        target_lang=req.target_lang
    )

@app.get("/")
async def root():
    return {"message": "✅ Bhashini Chat API READY! Test at /docs"}

@app.get("/health")
async def health():
    return {"status": "healthy"}
# ADD THIS at bottom of main.py
from fastapi.staticfiles import StaticFiles
app.mount("/static", StaticFiles(directory="static"), name="static")
