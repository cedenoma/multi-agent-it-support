
# Multi-Agent AI IT Support Assistant

## Project Overview

TECH 3500 - Final Project #2

The Multi-Agent AI IT Support Assistant is a web application
that uses four specialized AI agents to diagnose computer
problems, generate troubleshooting solutions, review their
quality, and deliver reviewed recommendations.

## AI Agents

1. Diagnosis Agent - Identifies problems and possible causes.
2. Troubleshooting Agent - Retrieves knowledge and generates solutions.
3. Review Agent - Evaluates accuracy, safety, and completeness.
4. Support Agent - Delivers the reviewed solution.

## Features

- Multi-agent collaboration
- Local diagnostic knowledge base
- Automated solution validation
- Agent feedback and revision loop
- Maximum of three revisions
- API retry and error recovery
- Agent activity log
- User feedback and follow-up diagnosis
- Responsive web interface

## Technologies

- Python
- Flask
- Google Gemini API
- HTML, CSS, and JavaScript
- Gunicorn
- GitHub

## Local Setup

1. Clone the repository.
2. Open the project folder.
3. Create a Python virtual environment:

       python -m venv .venv

4. Activate the environment on Windows PowerShell:

       .\.venv\Scripts\Activate.ps1

5. Install dependencies:

       python -m pip install -r requirements.txt

6. Create a .env file in the project root containing:

       GEMINI_API_KEY=your_api_key_here

7. Start the application:

       python app.py

8. Open http://127.0.0.1:5000 in your browser.

## Testing

Run the diagnostic tool tests:

    python test_tools.py

Run the automated workflow and recovery tests:

    python -m unittest test_workflow test_recovery -v

Run the live agent collaboration test:

    python test_agents.py

Run the controlled live revision experiment:

    python test_live_revision.py

Live tests require a valid Gemini API key and consume API requests.

## Evaluation Results

- Diagnostic tool tests: 4/4 passed
- Automated workflow tests: 5/5 passed
- API recovery tests: 3/3 passed
- Total automated tests: 12/12 passed
- Live network, printer, and performance tests: Passed
- Controlled live revision experiment: Passed
- User feedback and follow-up diagnosis: Passed
- Backend input validation: Passed

## Limitations

- Requires an internet connection and Gemini API access.
- AI-generated recommendations may contain inaccuracies.
- Keyword-based safety validation cannot detect every unsafe action.
- Agent activity is displayed after workflow completion.
- An alternative AI model is not currently configured.
- Automated test results do not guarantee overall AI accuracy.

## Security

The Gemini API key is stored in an environment variable.
The .env file and virtual environment are excluded from Git.

Do not publish API keys or other sensitive information.

## Deployment

The application was successfully deployed on Render
on December 10, 2026.

Live Application:
https://multi-agent-it-support.onrender.com/

Health Check:
https://multi-agent-it-support.onrender.com/health

GitHub Repository:
https://github.com/cedenoma/multi-agent-it-support

Deployment validation:
- Public backend health check: Passed
- Deployed web interface: Passed
- Live four-agent collaboration: Passed
- Backend input validation: Passed

The application uses Render's free hosting instance.
Initial requests after inactivity may experience delays.

## AI Assistance

ChatGPT was used to assist with development, debugging,
testing, and documentation.

## Conversation Memory and Clarification Update

The application now supports multi-turn conversations,
allowing agents to retain information from previous messages
during the current support session.

### Improvements

- Retains up to 10 recent conversation messages.
- Uses previous information during diagnosis and troubleshooting.
- Requests clarification when essential information is missing.
- Supports standalone and inline clarification formats.
- Considers previously unsuccessful troubleshooting attempts.
- Clears conversation memory when the session is resolved.
- Validates conversation history before processing.

### Additional Testing

Eight conversation-related automated tests cover context
retention, history limits, invalid history, clarification
handling, and backend history transmission.

A live multi-turn troubleshooting scenario was also
completed successfully during local testing.

### Limitations

- Conversation memory is temporary and is cleared when
  the page is refreshed.
- The application does not use persistent conversation storage.
- Multiple clarification rounds may be necessary.
- AI-generated troubleshooting recommendations may require
  additional human verification.

