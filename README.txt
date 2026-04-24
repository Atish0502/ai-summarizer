# AI Summarizer

A simple Flask app that summarizes long text into short bullet points using the OpenAI API.

## Files
- `app.py`
- `requirements.txt`
- `templates/index.html`

## Setup
1. Install Python.
2. Open this folder in VS Code.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set your OpenAI API key.

### Windows PowerShell
```powershell
setx OPENAI_API_KEY "your_api_key_here"
```

Close and reopen VS Code after setting the key.

## Run
```bash
python app.py
```

Open:
`http://127.0.0.1:5000`

## Notes
- The app needs a valid OpenAI API key.
- If the key is missing, the page still opens, but summarization will show an error message.
