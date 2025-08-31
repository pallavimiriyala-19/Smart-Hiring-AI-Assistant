from typing import Dict, List, Optional
import re
import validators

class TalentScoutBot:
    def __init__(self):
        self.current_step = "greeting"
        self.candidate_info = {}
        self.conversation_steps = [
            "greeting",
            "get_name",
            "get_email",
            "get_phone",
            "get_experience",
            "get_position",
            "get_location",
            "get_tech_stack",
            "technical_questions",
            "farewell"
        ]
        self.tech_questions = {
            "python": [
                "What are Python decorators and how do they work?",
                "Explain the difference between lists and tuples in Python.",
                "How does memory management work in Python?"
            ],
            "javascript": [
                "Explain the concept of closures in JavaScript.",
                "What is the difference between let, const, and var?",
                "How does the event loop work in JavaScript?"
            ],
            # Add more tech stacks and questions as needed
        }

    def validate_email(self, email: str) -> bool:
        """Validate email format."""
        return bool(validators.email(email))

    def validate_phone(self, phone: str) -> bool:
        """Validate phone number format."""
        phone_pattern = re.compile(r'^\+?1?\d{9,15}$')
        return bool(phone_pattern.match(phone))

    def generate_technical_questions(self, tech_stack: List[str]) -> List[str]:
        """Generate technical questions based on the candidate's tech stack."""
        questions = []
        for tech in tech_stack:
            tech = tech.lower()
            if tech in self.tech_questions:
                questions.extend(self.tech_questions[tech])
        return questions[:5]  # Return up to 5 questions

    def process_input(self, user_input: str) -> str:
        """Process user input and return appropriate response based on current step."""
        
        # Check for conversation ending keywords
        if user_input.lower() in ['exit', 'quit', 'bye', 'goodbye']:
            self.current_step = "farewell"
            return "Thank you for your time! We'll review your information and get back to you soon. Goodbye!"

        if self.current_step == "greeting":
            self.current_step = "get_name"
            return "Hi! I'm the TalentScout AI Hiring Assistant. Could you please tell me your full name?"

        elif self.current_step == "get_name":
            self.candidate_info['name'] = user_input
            self.current_step = "get_email"
            return "Nice to meet you, {}! Could you please provide your email address?".format(user_input)

        elif self.current_step == "get_email":
            if self.validate_email(user_input):
                self.candidate_info['email'] = user_input
                self.current_step = "get_phone"
                return "Great! Now, could you share your phone number?"
            return "That doesn't look like a valid email address. Could you please try again?"

        elif self.current_step == "get_phone":
            if self.validate_phone(user_input):
                self.candidate_info['phone'] = user_input
                self.current_step = "get_experience"
                return "How many years of experience do you have in the tech industry?"
            return "Please provide a valid phone number (e.g., +1234567890)."

        elif self.current_step == "get_experience":
            self.candidate_info['experience'] = user_input
            self.current_step = "get_position"
            return "What position(s) are you interested in?"

        elif self.current_step == "get_position":
            self.candidate_info['position'] = user_input
            self.current_step = "get_location"
            return "What is your current location?"

        elif self.current_step == "get_location":
            self.candidate_info['location'] = user_input
            self.current_step = "get_tech_stack"
            return "Please list your tech stack (programming languages, frameworks, and tools you're proficient in)."

        elif self.current_step == "get_tech_stack":
            tech_stack = [tech.strip() for tech in user_input.split(',')]
            self.candidate_info['tech_stack'] = tech_stack
            questions = self.generate_technical_questions(tech_stack)
            
            if not questions:
                self.current_step = "farewell"
                return "Thank you for sharing your information! We'll review it and get back to you soon."
            
            self.current_step = "technical_questions"
            return "Great! Let me ask you a few technical questions based on your skills:\n\n" + "\n".join(
                f"{i+1}. {q}" for i, q in enumerate(questions)
            )

        elif self.current_step == "technical_questions":
            self.current_step = "farewell"
            return """Thank you for completing the technical questions! We'll review your responses and get back to you soon.
                     Is there anything else you'd like to add before we wrap up?"""

        elif self.current_step == "farewell":
            return "Thank you for your time! We'll be in touch soon. Have a great day!"

        return "I'm sorry, I didn't understand that. Could you please try again?"
