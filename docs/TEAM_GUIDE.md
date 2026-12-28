# Five-member team guide

1. Team leader: `main.py`, `orchestration/orchestrator.py`, integration and GitHub.
2. Member 2: arXiv/PubMed loaders and `agents/research_agent.py`.
3. Member 3: `agents/data_agent.py`, `tools/text_utils.py`, JSON storage.
4. Member 4: `agents/analysis_agent.py`, `agents/literature_reviewer.py`.
5. Member 5: `agents/question_agent.py`, PDF loader, tests and documentation.

Each member submits their own code, a screenshot of a successful test/run, a short explanation in simple words, and one test or sample input/output. All members should understand the full workflow.

## Demo
Run `python main.py --demo`, open `outputs/research_report.md`, inspect `database/papers.json`, then run `python -m unittest discover -s tests -v`. For live search, run `python main.py --topic "battery recycling" --max-results 3`.

## Viva questions
What does the project do? It searches research databases and prepares an organised report. Why remove duplicates? To avoid counting the same paper twice. What does keyword analysis show? Common words in abstracts. Are suggested questions proven? No. What if an API fails? The report records the error. Does it understand PDF figures? With a Gemini key it describes them; the description must be checked. Why check original papers? Automated results may be incomplete or inaccurate.
