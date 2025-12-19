from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from app.ingest.loader import ingest_file
from app.blueprint.generator import generate_blueprint
from app.validate.checks import validate_blueprint

app = FastAPI(title="TNG Narrative OS (Mini)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class IngestReq(BaseModel):
    path: str = "/data/tng.csv"
    title: str | None = None
    source: str | None = None

class BlueprintReq(BaseModel):
    brief: str
    k: int = 8

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/ingest")
def ingest(req: IngestReq):
    return ingest_file(req.path, title=req.title, source=req.source)

@app.post("/blueprint")
def blueprint(req: BlueprintReq):
    return generate_blueprint(req.brief, k=req.k)

@app.post("/validate")
def validate(bp: dict):
    return validate_blueprint(bp)

@app.post("/demo/run")
def demo(req: BlueprintReq):
    bp = generate_blueprint(req.brief, k=req.k)
    report = validate_blueprint(bp)
    return {"blueprint": bp, "validation": report}
