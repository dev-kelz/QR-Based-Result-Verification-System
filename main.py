import json
import os

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from generate_qr import generate_qr_code

app = FastAPI(title="QR Result Verification")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RESULTS_PATH = os.path.join(BASE_DIR, "results.json")
QR_PATH = os.path.join(BASE_DIR, "static", "qr", "result_qr.png")
STATIC_DIR = os.path.join(BASE_DIR, "static")
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
templates = Jinja2Templates(directory=TEMPLATES_DIR)

with open(RESULTS_PATH, "r", encoding="utf-8") as handle:
    results = json.load(handle)

result_url = os.getenv("RESULT_URL") or results.get("verification_url") or "https://example.com/results/20240123"

if not os.path.exists(QR_PATH):
    generate_qr_code(result_url, QR_PATH)


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="results.html",
        context={"results": results, "qr_image": "qr/result_qr.png"},
    )


@app.get("/api/results")
async def get_results():
    return results


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
