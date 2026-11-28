# AI Email Assistant

## Overview
An AI-powered email generation assistant developed using Python and Google's Gemini API.

The application generates professional emails based on user inputs, including email purpose, recipient, tone, and important points.

## Features
- AI-powered email generation
- Dynamic prompt construction
- Custom recipient and tone inputs
- Professional subject and email body generation
- API error handling and retry mechanism
- Environment variable-based API key management

## Tech Stack
- Python
- Google Gemini API
- Google GenAI SDK
- python-dotenv

## Project Structure
- `main.py` – Handles user interaction and input collection.
- `email_agent.py` – Contains email generation logic.

## Setup and Execution

1. Clone the repository.
2. Install dependencies:

   `pip install -r requirements.txt`

3. Create a `.env` file:

   `GEMINI_API_KEY=your_api_key`

4. Run the application:

   `python main.py`

## Future Improvements
- Email refinement and rewriting
- Multiple email templates
- Tone customization
- Interactive menu
- Email delivery integration

## Project Series
Part of my 7 Days – 7 AI Agents learning and development series.
**Vavilla Krishnaveni**
