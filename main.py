import os
from fastapi import FastAPI, Request
from google import genai

app = FastAPI()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

@app.post("/alexa")
async def alexa_endpoint(request: Request):
    data = await request.json()

    req = data.get("request", {})
    intent = req.get("intent", {})
    slots = intent.get("slots", {})
    query = slots.get("query", {}).get("value", "")

    if not query:
        return alexa_response(
            "No entendí la pregunta. Probá diciendo: pregunta y tu consulta."
        )

    resp = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=query
    )

    return alexa_response(resp.text[:900])


def alexa_response(text):
    return {
        "version": "1.0",
        "response": {
            "outputSpeech": {
                "type": "PlainText",
                "text": text
            },
            "shouldEndSession": False
        }
    }
