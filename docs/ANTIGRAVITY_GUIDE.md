# Step-by-step guide (Windows + Antigravity)

## Setup
1. Install Python 3.11 or newer (tick "Add Python to PATH") and Antigravity.
2. Unzip the project. In Antigravity choose Open Folder and select the folder that contains `main.py`.
3. Open the terminal and run these one by one:

       py -m venv .venv
       .venv\Scripts\python -m pip install -r requirements.txt

4. Create an API key in Google AI Studio (aistudio.google.com).
5. Copy `.env.example`, rename the copy to `.env`, and paste the key after `GEMINI_API_KEY=`.
   Never share or upload `.env`.

## Run
6. Tests (expect OK):  `.venv\Scripts\python -m unittest discover -s tests`
7. Demo with AI:  `.venv\Scripts\python main.py --demo --csv examples/sample_data.csv`
8. Live search:  `.venv\Scripts\python main.py --topic "battery recycling" --max-results 3`
9. Web app:  `.venv\Scripts\python -m streamlit run app.py`
10. In the web app, upload a PDF that has a figure, and a CSV. Check the summary,
    hypotheses, figure descriptions and warnings.

## Agent prompts (use when needed)
Check everything:
> Read the project. Run the tests, the demo, a live search and the Streamlit app.
> Do not read out or print .env. Fix failures with the smallest change and tell me what changed.

Fix an error:
> I ran <command> and got this error: <paste error>. Explain the cause in simple
> English, fix it, and run the tests again.

Prepare for the viva:
> Explain each file and the workflow in simple English, then ask me 10 viva questions.

## Common problems
- "Skipped: no GEMINI_API_KEY": `.env` is missing, misnamed (`.env.txt`) or empty.
- Model not found: set `GEMINI_MODEL` in `.env` to a model listed in AI Studio.
- Quota or 429 error: wait and retry, or check your limits in AI Studio.
