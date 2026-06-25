import os
import json
from typing import List, Optional
import pypdf
from pydantic import BaseModel, Field

# Define Pydantic structures matching exactly what app.py expects
class WorkExperience(BaseModel):
    company: str = Field(description="Name of the company or organization")
    role: str = Field(description="Job title or role held")
    duration: str = Field(description="Period of employment, e.g., 2021-2023")
    description: str = Field(description="Key responsibilities and achievements")

class ResumeProfile(BaseModel):
    name: str = Field(description="Candidate's full name")
    email: Optional[str] = Field(default="", description="Candidate's email address")
    skills: List[str] = Field(description="List of technical, analytical, or domain-specific skills")
    experience: List[WorkExperience] = Field(description="Work history details")
    education: List[str] = Field(description="Academic degrees, schools, and certifications")
    summary: str = Field(description="A short professional summary of the candidate")

class ResumeAgent:
    def __init__(self):
        pass

    def analyze_resume(self, pdf_file) -> dict:
        """
        Delegates resume parsing to the resume_parser tool with clean integration hooks.
        """
        try:
            # Import tool locally to avoid circular dependencies
            from tools.mcp_tools import resume_parser
            return resume_parser(pdf_file)
            
        except Exception as e:
            # Fallback safe dict layout in case everything else fails
            return {
                "name": "Extraction Error",
                "email": "",
                "skills": [],
                "experience": [],
                "education": [],
                "summary": f"Could not analyze resume. Error: {str(e)}"
            }