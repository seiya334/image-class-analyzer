from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class AnalysisRequest(BaseModel):
    image_path: str

SUCCESS_PATH = "/image/d03f1d36ca69348c51aa/c413eac329e1c0d03/test.jpg"

@app.post("/analyze")
def analyze(request: AnalysisRequest):
    if request.image_path == SUCCESS_PATH:
        return {
            "success": True,
            "message": "success",
            "estimated_data": {
                "class": 3,
                "confidence": 0.8683
            }
        }
    else:
        return {
            "success": False,
            "message": "Error:E50012",
            "estimated_data": {}
        }

@app.get("/health")
def health_check():
    return {"status": "ok"}