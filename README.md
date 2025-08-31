# TalentScout AI Hiring Assistant

An intelligent chatbot designed to assist in the initial screening of technical candidates for TalentScout recruitment agency.

## Features

- Interactive chat interface using Streamlit
- Collects essential candidate information
- Validates input data (email, phone number)
- Generates technical questions based on candidate's tech stack
- Maintains conversation context
- Handles sensitive information securely
- Provides graceful conversation endings

## Installation

1. Clone the repository:
```bash
git clone https://github.com/your-username/talentscout-hiring-assistant.git
cd talentscout-hiring-assistant
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the Streamlit app:
```bash
streamlit run app.py
```

2. Open your browser and navigate to the provided URL (typically http://localhost:8501)

3. Start interacting with the chatbot!

## Project Structure

- `app.py`: Main Streamlit application
- `chatbot.py`: Core chatbot logic and conversation handling
- `utils.py`: Utility functions for data validation and processing
- `requirements.txt`: Project dependencies

## Technical Details

### Libraries Used
- Streamlit: Web interface
- OpenAI GPT: Language model for natural conversation
- Python standard libraries for validation and data handling

### Architecture
- Session-based conversation management
- Modular design for easy expansion
- Secure data handling practices

## Data Privacy

- All candidate data is handled securely
- No persistent storage of sensitive information
- Compliant with basic data privacy practices

## Development

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support, please open an issue in the GitHub repository.
