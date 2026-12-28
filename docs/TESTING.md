# Testing

Run offline tests: `python -m unittest discover -s tests -v`. They check duplicate removal, keyword counting, and the complete offline workflow including report and JSON output, plus AI features with a fake (mock) model. Live APIs require an internet connection and must be tested separately with `python main.py --topic "battery recycling" --max-results 3`.
