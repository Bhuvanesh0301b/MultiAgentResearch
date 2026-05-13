import json
import re
from agents.base_agent import BaseAgent

class ResearchAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ResearchAgent",
            system_prompt="""You are an expert research agent. Your job is to:
1. Analyze the research topic thoroughly
2. Break it down into key sub-questions
3. Identify the most important aspects to investigate
4. Return a structured research plan

Respond ONLY with a valid JSON object containing:
{
  "main_topic": "the core research topic",
  "sub_questions": ["question1", "question2", "question3"],
  "search_queries": ["query1", "query2", "query3"],
  "key_aspects": ["aspect1", "aspect2", "aspect3"]
}
No extra text, just the JSON."""
        )

    def create_research_plan(self, topic: str) -> dict:
        print(f"[ResearchAgent] Creating research plan for: {topic}")
        raw = self.run(f"Create a comprehensive research plan for: {topic}")
        try:
            json_match = re.search(r'\{.*\}', raw, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
        except:
            pass
        # Fallback if JSON parsing fails
        return {
            "main_topic": topic,
            "sub_questions": [f"What is {topic}?", f"How does {topic} work?"],
            "search_queries": [topic, f"{topic} overview", f"{topic} latest research"],
            "key_aspects": ["definition", "applications", "future trends"]
        }