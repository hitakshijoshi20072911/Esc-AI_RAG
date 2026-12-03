.PHONY: install test api ui ingest eval-retrieval eval-generation

install:
	python -m pip install -e ".[api,rag,ui,dev]"

test:
	pytest

ingest:
	python scripts/ingest.py

api:
	uvicorn escai.api:app --reload --app-dir src --host 127.0.0.1 --port 8000

ui:
	streamlit run src/escai/ui.py

eval-retrieval:
	python scripts/evaluate_retrieval.py

eval-generation:
	python scripts/evaluate_generation.py
