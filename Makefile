.PHONY: setup data train eval serve test lint format clean

setup:
	python -m venv .venv
	.venv\Scripts\activate.bat && \
	python -m pip install --upgrade pip && \
	pip install -r requirements.txt

data:
	python scripts/prep_data.py

train:
	python scripts/train.py

eval:
	python scripts/evaluate.py

serve:
	uvicorn src.api.app:app --host 0.0.0.0 --port 8080

test:
	pytest tests/ -v

lint:
	flake8 src tests scripts
	black --check src tests scripts
	isort --check-only src tests scripts

format:
	black src tests scripts
	isort src tests scripts

clean:
	rm -rf artifacts/*
	rm -rf data/processed/*
	rm -rf data/interim/*
	rm -rf .pytest_cache
	rm -rf .coverage
	find . -type d -name __pycache__ -exec rm -r {} +
