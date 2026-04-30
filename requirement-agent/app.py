from fastapi import FastAPI
from models.schema import RequirementRequest
from agent.analyzer import RequirementAnalyzerAgent
from utils.exporter import export_to_markdown

app = FastAPI()
agent = RequirementAnalyzerAgent()

@app.get("/")
def root():
    return {"msg": "Requirement Agent Running"}

@app.post("/analyze")
def analyze(req: RequirementRequest):
    result = agent.analyze(req.requirement)
    file_path = export_to_markdown(result["markdown"])
    return {
        "analysis": result["analysis"],
        "markdown_file": file_path
    }
