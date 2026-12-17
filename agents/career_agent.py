import os
import json
from typing import List
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

# Define Pydantic schema for structured career roadmap
class RoadmapStep(BaseModel):
    title: str = Field(description="Milestone name, e.g., Master Advanced Data Structures")
    duration: str = Field(description="Estimated timeframe, e.g., Weeks 1-3 or Month 1")
    description: str = Field(description="Detailed study topics, methodologies, and suggested resources")

class RecommendedProject(BaseModel):
    title: str = Field(description="Name of the portfolio project")
    description: str = Field(description="Overview of the system to build and implementation details")
    skills_demonstrated: List[str] = Field(description="List of gap skills this project proves competence in")

class CareerRoadmap(BaseModel):
    steps: List[RoadmapStep] = Field(description="Chronological learning steps to take")
    projects: List[RecommendedProject] = Field(description="Recommended practical portfolio projects")
    time_estimate: str = Field(description="Estimated total transition duration, e.g., 4-6 months")

class CareerPlanningAgent:
    def __init__(self):
        # Configure Gemini API using environment variable
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY environment variable is not set.")
        self.client = genai.Client(api_key=api_key)

    def generate_roadmap(self, missing_skills: List[str], target_role: str, experience_years: int) -> dict:
        """
        Generates a step-by-step career transition learning path and projects based on missing skills and experience.
        """
        missing_str = ", ".join(missing_skills) if missing_skills else "None"
        
        prompt = f"""
        You are an elite career development strategist and engineering mentor.
        Develop an actionable career transition roadmap for a candidate transitioning to a target role.
        
        Target Role: {target_role}
        Candidate Experience Level: {experience_years} years of professional experience
        Identified Skill Gaps (Missing Skills): {missing_str}
        
        Design a structured JSON response containing:
        1. steps: A list of step-by-step learning milestones to bridge the skill gaps (title, duration, description).
        2. projects: A list of recommended hands-on portfolio projects (title, description, skills_demonstrated).
        3. time_estimate: An overall timeframe estimate to achieve transition readiness.
        
        Calibrate the learning pace and project complexity to their experience level ({experience_years} years).
        """
        
        try:
            # New SDK accepts Pydantic model directly — no manual schema cleaning needed
            response = self.client.models.generate_content(
                model='gemini-3.5-flash-lite',
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=CareerRoadmap,
                )
            )
            return json.loads(response.text)
            
        except Exception as e:
            # Safe fallback if API call fails
            return {
                "steps": [
                    {
                        "title": "Initial Learning Phase",
                        "duration": "Ongoing",
                        "description": f"Failed to generate structured roadmap: {str(e)}"
                    }
                ],
                "projects": [],
                "time_estimate": "N/A"
            }
