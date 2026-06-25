import re
import html
from typing import Tuple

# Max file size limit: 5 MB
MAX_FILE_SIZE_BYTES = 5 * 1024 * 1024

# Common prompt injection phrases (case-insensitive checks)
PROMPT_INJECTION_PATTERNS = [
    r"ignore\s+(?:all\s+)?previous\s+instructions",
    r"system\s+override",
    r"bypass\s+restrictions",
    r"you\s+are\s+now\s+a\s+",
    r"do\s+not\s+follow\s+instructions",
    r"ignore\s+the\s+system\s+prompt"
]

def validate_file(uploaded_file) -> Tuple[bool, str]:
    """
    Validates file format (must be PDF) and file size (under 5MB).
    Returns (is_valid, error_message).
    """
    if uploaded_file is None:
        return False, "No file uploaded."
    
    # 1. Check file suffix
    filename = uploaded_file.name.lower()
    if not filename.endswith('.pdf'):
        return False, "Security Error: Only PDF documents are allowed."
        
    # 2. Check file size
    try:
        # In Streamlit, uploaded_file can be read to find size
        file_size = uploaded_file.size
    except AttributeError:
        # Fallback if size attribute is missing
        uploaded_file.seek(0, 2)
        file_size = uploaded_file.tell()
        uploaded_file.seek(0)
        
    if file_size > MAX_FILE_SIZE_BYTES:
        return False, f"Security Error: File size exceeds the maximum limit of 5 MB (size: {file_size / (1024*1024):.2f} MB)."
        
    return True, ""

def sanitize_text(text: str) -> str:
    """
    Sanitizes user input text to prevent XSS/HTML injection.
    """
    if not text:
        return ""
    # Escape HTML characters
    escaped = html.escape(text)
    # Strip basic dangerous tags/sequences if present
    cleaned = re.sub(r'<[^>]*>', '', escaped)
    return cleaned.strip()

def check_prompt_injection(text: str) -> Tuple[bool, str]:
    """
    Scans input for common prompt injection patterns.
    Returns (has_injection, message).
    """
    if not text:
        return False, ""
        
    lower_text = text.lower()
    for pattern in PROMPT_INJECTION_PATTERNS:
        if re.search(pattern, lower_text):
            return True, "Security Alert: Suspicious system-override pattern detected in inputs."
            
    return False, ""
