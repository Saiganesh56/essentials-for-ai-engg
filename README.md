# AI Chatbot

An interactive chatbot built with Streamlit and Pydantic AI. The app provides a chat interface and maintains conversation history within the current Streamlit session.

This project can be deployed for free on [Streamlit Community Cloud](https://streamlit.io/cloud).

## Features

- Interactive chat interface
- Conversation memory across prompts
- Animated, streaming-style bot responses
- Google Gemini model support through Pydantic AI

## Project Files

- `frontend.py` - Streamlit user interface and chat session handling
- `Base_model.py` - Pydantic AI chatbot implementation
- `pyproject.toml` - Project metadata and dependencies
- `.env` - Local environment variables

## Requirements

- Python 3.14 or newer
- A GitHub account
- A Streamlit Community Cloud account
- A Google AI API key

## Run Locally

1. Clone or open this project.
2. Create a virtual environment and install dependencies:

   ```powershell
   uv sync
   ```

3. Create a `.env` file in the project directory.
4. Add your Google AI API key:

   ```env
   GOOGLE_API_KEY=your_api_key_here
   ```

   Keep `.env` private and do not commit API keys to source control.

Start the Streamlit application from the project directory:

```powershell
uv run streamlit run frontend.py
```

Streamlit will print a local URL, usually `http://localhost:8501`, that you can open in a browser.

## Deploy to Streamlit Community Cloud

## Configure the API key

Community Cloud does not use the local `.env` file. After creating the app:

1. Open the app settings.
2. Go to **Secrets**.
3. Add the key using the TOML format expected by Streamlit:

   ```toml
   GOOGLE_API_KEY = "your_api_key_here"
   ```

4. Save the secrets and restart the app if necessary.

Pydantic AI and `python-dotenv` load the environment variable locally from `.env`. `Base_model.py` also reads `GOOGLE_API_KEY` from Streamlit secrets and places it in the application environment for Pydantic AI.

## Dependency setup

The repository includes a `requirements.txt` file with the dependencies needed for Community Cloud:

```text
dotenv>=0.9.9
pydantic-ai>=2.83.0
streamlit>=1.68.0
```

Community Cloud installs these packages before starting `frontend.py`.

## Verify the deployment

After deployment, open the app URL and submit a chat prompt. Check the Streamlit **Logs** page if the app fails to start or cannot connect to the model.

## Usage

1. Open the application in your browser.
2. Enter a question in the chat input.
3. The bot displays a response and keeps the conversation context for follow-up questions.