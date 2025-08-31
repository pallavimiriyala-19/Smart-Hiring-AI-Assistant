import re
from typing import Dict, List, Optional
import json
from datetime import datetime

def sanitize_input(text: str) -> str:
    """Remove any potentially harmful characters from input."""
    return re.sub(r'[<>&;]', '', text)

def validate_candidate_info(info: Dict) -> bool:
    """Validate that all required candidate information is present."""
    required_fields = ['name', 'email', 'phone', 'experience', 'position', 'location', 'tech_stack']
    return all(field in info for field in required_fields)

def save_candidate_data(candidate_info: Dict) -> None:
    """Save candidate information to a JSON file (for demonstration purposes)."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"candidate_{timestamp}.json"
    
    # Add timestamp to candidate info
    candidate_info['submission_time'] = timestamp
    
    try:
        with open(filename, 'w') as f:
            json.dump(candidate_info, f, indent=4)
    except Exception as e:
        print(f"Error saving candidate data: {e}")

def format_response(text: str) -> str:
    """Format the chatbot's response for better readability."""
    return text.strip().replace('\n\n', '\n')
