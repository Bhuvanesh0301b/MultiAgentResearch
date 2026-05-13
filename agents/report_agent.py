from agents.base_agent import BaseAgent

class ReportAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ReportAgent",
            system_prompt="""You are an expert professional report writer. Your job is to:
1. Transform summarized research into a polished, professional report
2. Structure content with clear headings and sections
3. Write in a formal, authoritative tone
4. Make the report ready for business or academic use

Always use this structure:
# [Topic] Research Report

## Executive Summary
## Background & Context
## Key Findings
## Detailed Analysis
## Conclusion & Recommendations
## References & Sources"""
        )

    def generate_report(self, summary: str, topic: str) -> str:
        print(f"[ReportAgent] Generating final report for: {topic}")
        return self.run(
            f"Generate a complete professional research report on '{topic}' using this summarized data:\n\n{summary}"
        )