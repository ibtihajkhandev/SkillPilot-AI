import os
import json
import pypdf
import google.generativeai as genai

def file_reader(file_path: str) -> str:
    """
    Tool: Reads the raw contents of a local text or markdown file.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found at: {file_path}")
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def resume_parser(pdf_file) -> dict:
    """
    Tool: Extracts text from a PDF resume file and returns parsed JSON profile details using stable legacy route.
    """
    try:
        # 1. Extract text from the PDF file object
        reader = pypdf.PdfReader(pdf_file)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        
        clean_text = text.strip()
        if not clean_text:
            raise ValueError("No text could be extracted from the uploaded PDF resume.")
        
        # 2. Configure Gemini model using the bulletproof classic SDK
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY environment variable is not set.")
            
        genai.configure(api_key=api_key)
        
        # Using the standard direct string model path
        model = genai.GenerativeModel("gemini-3.5-flash-lite")
        
        prompt = f"""
        You are an expert resume parsing tool. Parse this resume text into a structured JSON object matching exactly this schema:

        {{
            "name": "Candidate's full name",
            "email": "Candidate's email address",
            "skills": ["List of technical, analytical, or domain-specific skills"],
            "experience": [
                {{
                    "company": "Name of the company",
                    "role": "Job title",
                    "duration": "Period of employment",
                    "description": "Key responsibilities"
                }}
            ],
            "education": ["Academic degrees, schools, and certifications"],
            "summary": "A short professional summary"
        }}

        Return ONLY the raw JSON string. Do not wrap it in markdown code blocks or ```json.
        
        Resume content:
        {clean_text}
        """
        
        response = model.generate_content(prompt)
        
        # Clean response text just in case markdown blocks are present
        response_text = response.text.strip()
        if response_text.startswith("```"):
            response_text = response_text.split("```")[1]
            if response_text.startswith("json"):
                response_text = response_text[4:]
        
        return json.loads(response_text.strip())
        
    except Exception as e:
        raise RuntimeError(f"Error parsing resume in tool: {str(e)}")
