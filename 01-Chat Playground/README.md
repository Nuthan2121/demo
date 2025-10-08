# Gemini Chatbot

This is a simple educational chatbot built on top of Google Gemini API with customizable system messages.

## Setup

1. Install the required dependencies using `uv` (recommended) or `pip`:

   Using uv (recommended):

   ```bash
   uv pip install -r requirements.txt
   ```

   Using pip:

   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file from the `.env.example` file and add your Google API key:

   ```bash
   cp .env.example .env
   ```

   Then edit the `.env` file to add your API key:

   ```bash
   GOOGLE_API_KEY=your-google-api-key-here
   ```

3. Alternative ways to set your Google API key as an environment variable:
   - On Windows (Command Prompt):

     ```cmd
     set GOOGLE_API_KEY=your-google-api-key
     ```

   - On Windows (PowerShell):

     ```powershell
     $env:GOOGLE_API_KEY="your-google-api-key"
     ```

   - On macOS/Linux:

     ```bash
     export GOOGLE_API_KEY=your-google-api-key
     ```

## Running the Chatbot

```bash
python chatbot.py
```

The chatbot will be accessible through a Gradio interface. The default system message is designed for educational purposes, but you can customize it to change the assistant's behavior.
