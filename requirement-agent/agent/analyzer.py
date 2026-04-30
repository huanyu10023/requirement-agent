from agent.prompt import build_analysis_prompt
from utils.llm import call_llm
from agent.parser import parse_result

class RequirementAnalyzerAgent:
    def analyze(self, requirement: str):
        prompt = build_analysis_prompt(requirement)
        result = call_llm(prompt)
        return {
            "analysis": parse_result(result),
            "markdown": result
        }
