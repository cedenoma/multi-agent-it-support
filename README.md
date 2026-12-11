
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
  
## Intent Detection and Automatic Session Closure

The application includes a rule-based intent detection module
that identifies common conversational messages before activating
the multi-agent troubleshooting workflow.

### Features

- Responds naturally to greetings and acknowledgments.
- Automatically closes a session when the user indicates
  that assistance is no longer needed.
- Clears conversation memory when a session closes.
- Preserves conversation memory when the user expresses thanks.
- Avoids unnecessary Gemini API calls for recognized
  conversational messages.
- Routes unresolved IT problems through the existing
  four-agent workflow.

### Updated Automated Test Results

| Test Category | Passed |
|---|---:|
| Diagnostic Tools | 4/4 |
| Workflow and Revision Loop | 5/5 |
| API Recovery | 3/3 |
| Conversation Memory | 8/8 |
| Intent Detection | 8/8 |
| Total | 28/28 |

Run the automated tests using:

```bash
python test_tools.py
python -m unittest test_workflow test_recovery test_conversation test_intent -v
```

### Local Validation

Local browser testing confirmed successful greeting responses,
acknowledgments, automatic session closure, and conversation
memory clearing.

The browser console confirmed that conversationHistory.length
returned 0 after session closure.

### Limitations

Intent detection uses predefined phrases rather than an AI
classification model. Unrecognized conversational expressions
may still activate the multi-agent workflow.

## Safe Link Handling and Response Formatting

The application supports clickable HTTPS links and basic
Markdown formatting in AI-generated responses.

### Features

- Clickable official manufacturer support links.
- Bold text formatting and preserved numbered instructions.
- Trusted domain allowlist for clickable URLs.
- Blocking of untrusted domains and unsafe URL schemes.
- Links open in a new browser tab.
- Safe rendering using DOM elements instead of raw HTML.
- Concise responses to driver and utility download requests.
- Updated Troubleshooting and Review Agent instructions
  to discourage invented download URLs.

### Final Automated Test Results

| Test Category | Passed |
|---|---:|
| Diagnostic Tools | 4/4 |
| Workflow and Revision Loop | 5/5 |
| API Recovery | 3/3 |
| Conversation Memory | 8/8 |
| Intent Detection | 8/8 |
| Link Security | 12/12 |
| Markdown Rendering | 4/4 |
| Total | 44/44 |

Run the complete automated test suite:

```bash
python test_tools.py
python -m unittest test_workflow test_recovery test_conversation test_intent -v
node test_links.js
```

### Local Browser Validation

The application successfully provided a clickable official
Epson support link in response to a printer driver and fax
utility request for Windows 11.

All four agents completed their assigned tasks, and the
Review Agent approved the response without revisions.
The link successfully opened the official Epson website
in a new browser tab.

### Limitations

- Trusted domain validation does not independently verify
  individual download URLs, redirects, or device compatibility.
- Markdown support is limited to basic formatting.
- AI-generated links may still be inaccurate.
- JavaScript rendering tests use a simulated DOM environment.
- Users should confirm device compatibility before
  downloading or installing software.


## Curated Manufacturer Support Links

The application includes a curated support directory containing
21 manufacturer support websites.

### Features

- Manufacturer identification and product alias recognition.
- Retrieval of predefined official support URLs.
- Rejection of URLs outside the curated directory for direct
  support link requests.
- Clickable HTTPS links.
- Support link retrieval displayed in the Agent Activity Log.
- Clarification questions when the manufacturer is unknown.

### Validation Results

The Epson support link was successfully retrieved, reviewed,
displayed, and manually opened in the browser.

An incorrect model-specific Epson URL was rejected by the
Review Agent.

### Limitations

The curated directory does not automatically verify website
availability or product compatibility in real time.
Users must confirm their exact product model and operating
system before downloading drivers or utilities.

## Final Automated Testing Results

| Test Category | Passed | Total |
|---|---:|---:|
| Diagnostic tools | 4 | 4 |
| Workflow and revision loop | 5 | 5 |
| API failure and recovery | 3 | 3 |
| Conversation memory | 8 | 8 |
| Intent detection | 8 | 8 |
| Curated support links | 10 | 10 |
| Link security | 12 | 12 |
| Markdown rendering | 4 | 4 |
| Total | 54 | 54 |

All 54 automated checks passed.

These results represent the implemented test cases and do not
guarantee that every possible IT support scenario will succeed.

### Additional Test Command

```bash
python -m unittest test_support_links -v
```

