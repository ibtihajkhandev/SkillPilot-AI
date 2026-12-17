import os
import json
from typing import List
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

# Define Pydantic schema for structured skill gap report
class SkillGapReport(BaseModel):
    matching_skills: List[str] = Field(description="Skills the candidate already has that align with the target role")
    missing_skills: List[str] = Field(description="Critical skills or technologies required for the target role that the candidate lacks")
    overlap_percentage: float = Field(description="Estimated percentage match of current skills to target career requirements (0.0 to 100.0)")
    explanation: str = Field(description="Detailed summary explaining the skill alignment and critical gaps to bridge")

class SkillAnalysisAgent:
    def __init__(self):
        # Configure Gemini API using environment variable
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY environment variable is not set.")
        self.client = genai.Client(api_key=api_key)

    def analyze_gaps(self, extracted_skills: List[str], target_role: str) -> dict:
        """
        Compares the candidate's extracted skills against the target role requirements and returns a structured gap analysis.
        """
        skills_str = ", ".join(extracted_skills) if extracted_skills else "None listed"
        
        prompt = f"""
        You are a senior technical recruiter and talent advisor.
        Compare the candidate's existing skills against the typical requirements of the target career role.
        
        Candidate's current skills:
        {skills_str}
        
        Target Career Role:
        {target_role}
        
        Analyze the skills overlap and output a structured JSON report containing:
        1. matching_skills: list of skills that align with the target role.
        2. missing_skills: list of critical skills/technologies the candidate needs to acquire.
        3. overlap_percentage: estimated compatibility score (0.0 to 100.0).
        4. explanation: a clear, concise overview of the findings.
        """
        
        try:
            # New SDK accepts Pydantic model directly — no manual schema cleaning needed
            response = self.client.models.generate_content(
                model='gemini-3.5-flash-lite',
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=SkillGapReport,
                )
            )
            return json.loads(response.text)
            
        except Exception as e:
            # Safe fallback if API call fails
            return {
                "matching_skills": [],
                "missing_skills": [],
                "overlap_percentage": 0.0,
                "explanation": f"Failed to compute skill gap analysis. Error: {str(e)}"
            }
