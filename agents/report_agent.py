import os
import json
from typing import List
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

# Define Pydantic schema for structured final report output
class FinalReport(BaseModel):
    executive_summary: str = Field(description="High-level synthesis of candidate's transition potential and overall readiness")
    immediate_actions: List[str] = Field(description="Top 3-5 high-priority immediate actions to kickstart the transition")
    long_term_outlook: str = Field(description="Insights on industry demand, growth prospects, and career trajectory for the target role")

class FinalReportAgent:
    def __init__(self):
        # Configure Gemini API using environment variable
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY environment variable is not set.")
        self.client = genai.Client(api_key=api_key)

    def generate_final_report(self, profile: dict, gap_report: dict, roadmap: dict, target_role: str) -> dict:
        """
        Synthesizes the parsed profile, skill gap report, and learning roadmap into a unified final executive report.
        """
        prompt = f"""
        You are a principal career transition coach and executive talent consultant.
        Synthesize the following candidate data to produce a cohesive career transition report for the role of '{target_role}':
        
        Candidate Profile Summary:
        {profile.get('summary', 'No summary available.')}
        
        Current Compatibility Score:
        {gap_report.get('overlap_percentage', 0.0)}%
        
        Identified Gaps:
        {', '.join(gap_report.get('missing_skills', []))}
        
        Recommended Roadmap Plan:
        - Total Transition Time: {roadmap.get('time_estimate', 'N/A')}
        - Key Projects: {', '.join([p.get('title') for p in roadmap.get('projects', [])])}
        
        Provide a structured executive synthesis:
        1. executive_summary: A premium-quality synthesis of their pivot potential and general strategy.
        2. immediate_actions: A list of 3-5 clear, highly-actionable next steps to take.
        3. long_term_outlook: The long-term opportunities, potential career tracks, and market insights for this role.
        """
        
        try:
            # New SDK accepts Pydantic model directly — no manual schema cleaning needed
            response = self.client.models.generate_content(
                model='gemini-3.5-flash-lite',
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=FinalReport,
                )
            )
            return json.loads(response.text)
            
        except Exception as e:
            # Safe fallback if API call fails
            return {
                "executive_summary": "Failed to synthesize final executive report.",
                "immediate_actions": ["Review target career gaps manually", "Create custom learning plan"],
                "long_term_outlook": f"Synthesis error details: {str(e)}"
            }
