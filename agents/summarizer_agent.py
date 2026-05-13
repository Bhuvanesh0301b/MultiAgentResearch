from agents.base_agent import BaseAgent

class SummarizerAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="SummarizerAgent",
            system_prompt="""You are an expert research summarizer. Your job is to:
1. Analyze raw research data from multiple sources
2. Extract the most relevant and accurate information
3. Identify patterns, trends, and key insights
4. Create a coherent, well-structured summary

Be concise but comprehensive. Highlight the most important findings clearly.
Organize your summary with clear sections: Overview, Key Findings, Important Details, Trends."""
        )

    def summarize(self, raw_content: str, topic: str) -> str:
        print(f"[SummarizerAgent] Summarizing research on: {topic}")
        return self.run(
            f"Summarize this research data about '{topic}' into a clear, structured summary:\n\n{raw_content}"
        )