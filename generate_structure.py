import os
from pathlib import Path

"""
This script generates the Production MLOps folder structure.
You can modify or reuse it for other templates (research, llmops, hybrid).
Just run:
    python generate_structure.py
"""

def create_file(path, content=""):
    """Create a file with optional content."""
    Path(path).write_text(content)
    print(f"📄 Created file: {path}")

def create_structure():
    """Generate the complete ML project directory structure."""
    # Define the root directory (current directory)
    root = Path.cwd()
    
    # Define all directories
    directories = [
        # Source code directories
        "src/data",
        "src/features",
        "src/models",
        "src/pipelines",
        "src/api",
        "src/monitoring",
        "src/utils",
        # Configuration directory
        "configs",
        # Data directories
        "data/raw",
        "data/interim",
        "data/processed",
        # Artifacts directories
        "artifacts/models",
        "artifacts/metrics",
        "artifacts/logs",
        # Experiment tracking
        "mlruns",
        # Experimentation directories
        "experiments",
        "experiments/notebooks",
        "experiments/models",
        "experiments/data",
        "experiments/configs",
        "experiments/results",
        "experiments/reports",
        # Other directories
        "notebooks",
        "tests",
        "scripts",
        "docker",
        "ci_cd",
        # DVC directories
        "dvc/data",
        "dvc/models",
        "dvc/metrics",
    ]


import os
from pathlib import Path
import json

"""
This script generates the Production MLOps folder structure.
You can modify or reuse it for other templates (research, llmops, hybrid).
Just run:
    python generate_structure.py
"""

def create_file(path, content=""):
    """Create a file with optional content."""
    Path(path).write_text(content)
    print(f"📄 Created file: {path}")

def create_experiment_notebook():
    """Create a template Jupyter notebook for experiments."""
    notebook = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# ML Experiment Template\n",
                    "\n",
                    "**Experiment ID**: EXP-001\n",
                    "**Date**: 2025-09-28\n",
                    "**Author**: Your Name\n",
                    "\n",
                    "## Objective\n",
                    "Describe the experiment objective here\n",
                    "\n",
                    "## Setup\n"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": [
                    "import mlflow\n",
                    "import pandas as pd\n",
                    "import numpy as np\n",
                    "from pathlib import Path\n",
                    "\n",
                    "# Set up MLflow tracking\n",
                    "mlflow.set_tracking_uri('sqlite:///../../mlruns/mlflow.db')\n",
                    "mlflow.set_experiment('experiment-001')"
                ]
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    return json.dumps(notebook, indent=2)

def create_structure():
    """Generate the complete ML project directory structure."""
    # Define directories
    directories = [
        # Source code directories
        "src/data",
        "src/features",
        "src/models",
        "src/pipelines",
        "src/api",
        "src/monitoring",
        "src/utils",
        # Configuration directory
        "configs",
        # Data directories
        "data/raw",
        "data/interim",
        "data/processed",
        # Artifacts directories
        "artifacts/models",
        "artifacts/metrics",
        "artifacts/logs",
        # Experiment tracking
        "mlruns",
        # Experimentation directories
        "experiments",
        "experiments/notebooks",
        "experiments/models",
        "experiments/data",
        "experiments/configs",
        "experiments/results",
        "experiments/reports",
        # Other directories
        "notebooks",
        "tests",
        "scripts",
        "docker",
        "ci_cd",
        # DVC directories
        "dvc/data",
        "dvc/models",
        "dvc/metrics",
    ]
    
    # Create directories
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"📁 Created directory: {directory}")
    
    # Create experiment files
    experiment_files = {
        "experiments/README.md": """# ML Experiments

This directory contains experimental work and research.

## Structure
- notebooks/: Jupyter notebooks for experiments
- models/: Experimental model implementations
- data/: Experiment-specific datasets
- configs/: Experiment configurations
- results/: Experimental results and metrics
- reports/: Detailed experiment documentation

## Usage
1. Create new experiment:
   ```bash
   cp configs/experiment_template.yaml configs/exp_001.yaml
   cp notebooks/experiment_template.ipynb notebooks/exp_001.ipynb
   ```
2. Track with MLflow:
   ```python
   mlflow.set_experiment("exp-001")
   ```
3. View results: `mlflow ui`
""",
        "experiments/configs/experiment_template.yaml": """experiment_id: EXP-001
name: experiment-name
description: Brief description
author: Your Name
date: 2025-09-28

data:
  train_path: data/train.csv
  test_path: data/test.csv
  features:
    - feature1
    - feature2
  target: target

model:
  type: RandomForest
  hyperparameters:
    n_estimators: 100
    max_depth: 10
    random_state: 42

mlflow:
  experiment_name: ${experiment_id}
  tags:
    purpose: research
    phase: development""",
        "experiments/notebooks/experiment_template.ipynb": create_experiment_notebook(),
        "experiments/models/experiment_model.py": """import mlflow
import yaml
from pathlib import Path

def run_experiment(config_path: str):
    \"\"\"Run an ML experiment with tracking\"\"\"
    # Load config
    with open(config_path) as f:
        config = yaml.safe_load(f)
    
    # MLflow tracking
    with mlflow.start_run(run_name=config['name']):
        mlflow.log_params(config['model']['hyperparameters'])
        
        # Your experiment code here
        
        # Log results
        metrics = {'metric1': 0.95}
        mlflow.log_metrics(metrics)"""
    }
    
    # Create experiment files
    for path, content in experiment_files.items():
        create_file(path, content)
    
    print("\n✅ Project structure created successfully!")
    print("\nNext steps:")
    print("1. Set up MLflow tracking: mlflow ui")
    print("2. Initialize DVC: dvc init")
    print("3. Start experimenting in experiments/notebooks/")

if __name__ == "__main__":
    create_structure()
    experiment_files = {
        # Example experiment notebook
        "experiments/notebooks/experiment_template.ipynb": """{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# ML Experiment Template\\n",
    "\\n",
    "**Experiment ID**: EXP-001\\n",
    "**Date**: 2025-09-28\\n",
    "**Author**: Your Name\\n",
    "\\n",
    "## Objective\\n",
    "Describe the experiment objective here\\n",
    "\\n",
    "## Setup\\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "source": [
    "import mlflow\\n",
    "import pandas as pd\\n",
    "import numpy as np\\n",
    "from pathlib import Path\\n",
    "\\n",
    "# Set up MLflow tracking\\n",
    "mlflow.set_tracking_uri('sqlite:///../../mlruns/mlflow.db')\\n",
    "mlflow.set_experiment('experiment-001')"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 4
}""",
        # Experiment configuration
        "experiments/configs/experiment_config_template.yaml": """experiment_id: EXP-001
name: experiment-name
description: Experiment description
author: Your Name
date: 2025-09-28

# Data configuration
data:
  train_path: ../data/train.csv
  test_path: ../data/test.csv
  features:
    - feature1
    - feature2
  target: target_column

# Model configuration
model:
  type: RandomForest
  hyperparameters:
    n_estimators: 100
    max_depth: 10
    random_state: 42

# MLflow tracking
mlflow:
  experiment_name: ${experiment_id}
  tags:
    purpose: experimentation
    phase: research""",
        
        # Experiment tracking utilities
        "experiments/utils.py": """import mlflow
import yaml
from pathlib import Path
from typing import Dict, Any

def load_experiment_config(config_path: str) -> Dict[str, Any]:
    \"\"\"Load experiment configuration\"\"\"
    with open(config_path) as f:
        return yaml.safe_load(f)

def setup_experiment(config: Dict[str, Any]) -> None:
    \"\"\"Set up MLflow experiment with configuration\"\"\"
    mlflow.set_experiment(config['mlflow']['experiment_name'])
    return mlflow.start_run(
        run_name=config['name'],
        tags=config['mlflow']['tags']
    )

def log_experiment_results(metrics: Dict[str, float], artifacts_dir: str) -> None:
    \"\"\"Log experiment results to MLflow\"\"\"
    mlflow.log_metrics(metrics)
    mlflow.log_artifacts(artifacts_dir)""",
        
        # Results template
        "experiments/results/results_template.md": """# Experiment Results

## Experiment Information
- **ID**: EXP-001
- **Name**: Experiment Name
- **Date**: 2025-09-28
- **Author**: Your Name

## Objective
Describe the experiment objective

## Methodology
Describe your approach

## Results
- Metric 1: value
- Metric 2: value

## Conclusions
Summarize your findings

## Next Steps
List recommended next steps""",
        
        # Example experiment script
        "experiments/models/experiment_model.py": """import mlflow
import pandas as pd
from pathlib import Path
from typing import Dict, Any

def run_experiment(config_path: str) -> None:
    \"\"\"Run a complete experiment with MLflow tracking\"\"\"
    # Load configuration
    config = load_experiment_config(config_path)
    
    # Start MLflow run
    with mlflow.start_run(run_name=config['name']):
        # Log parameters
        mlflow.log_params(config['model']['hyperparameters'])
        
        # Your experiment code here
        
        # Log results
        metrics = {'metric1': 0.95, 'metric2': 0.85}
        mlflow.log_metrics(metrics)
        
        # Save artifacts
        results_dir = Path('results') / config['experiment_id']
        results_dir.mkdir(parents=True, exist_ok=True)
        mlflow.log_artifacts(str(results_dir))""",

        # Experiment README
        "experiments/README.md": """# ML Experiments

This directory contains all experimental work, including:

## Directory Structure
- `notebooks/`: Jupyter notebooks for experiments
- `models/`: Experimental model implementations
- `data/`: Experiment-specific datasets
- `configs/`: Experiment configurations
- `results/`: Experimental results and metrics
- `reports/`: Detailed experiment reports

## Usage
1. Create a new experiment:
   ```bash
   cp configs/experiment_config_template.yaml configs/exp_001.yaml
   cp notebooks/experiment_template.ipynb notebooks/exp_001.ipynb
   ```

2. Track experiments with MLflow:
   ```python
   import mlflow
   mlflow.set_experiment("exp-001")
   with mlflow.start_run():
       # Your experiment code
       mlflow.log_params(params)
       mlflow.log_metrics(metrics)
   ```

3. View results:
   ```bash
   mlflow ui
   ```"""
    }
    
    # Create all files
    all_files = {
        **src_files,
        **config_files,
        **script_files,
        **test_files,
        **deployment_files,
        **experiment_files,
        **root_files
    }tructure():
    # Define the root directory (current directory)
    root = Path.cwd()

    # Define all directories
    directories = [
        # Source code directories
        "src/data",
        "src/features",
        "src/models",
        "src/pipelines",
        "src/api",
        "src/monitoring",
        "src/utils",
        # Configuration directory
        "configs",
        # Data directories
        "data/raw",
        "data/interim",
        "data/processed",
        # Artifacts directories
        "artifacts/models",
        "artifacts/metrics",
        "artifacts/logs",
        # Experiment tracking
        "mlruns",
        # Experimentation directories
        "experiments",
        "experiments/notebooks",
        "experiments/models",
        "experiments/data",
        "experiments/configs",
        "experiments/results",
        "experiments/reports",
        # Other directories
        "notebooks",
        "tests",
        "scripts",
        "docker",
        "ci_cd",
        # DVC directories
        "dvc/data",
        "dvc/models",
        "dvc/metrics",
    ]

    # Create all directories
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"📁 Created directory: {directory}")

    # Create __init__.py files in all src directories
    src_dirs = [d for d in directories if d.startswith("src/")]
    for src_dir in src_dirs:
        create_file(f"{src_dir}/__init__.py")

    # Create source code files
    src_files = {
        # Data module
        "src/data/loaders.py": "",
        "src/data/schemas.py": "",
        "src/data/split.py": "",
        # Features module
        "src/features/preprocess.py": "",
        "src/features/feature_store.py": "",
        # Models module
        "src/models/estimator.py": "",
        "src/models/train_loop.py": "",
        "src/models/registry.py": "",
        # Pipelines module
        "src/pipelines/train_pipeline.py": "",
        "src/pipelines/eval_pipeline.py": "",
        "src/pipelines/batch_infer_pipeline.py": "",
        # API module
        "src/api/app.py": "",
        "src/api/schemas.py": "",
        "src/api/service.py": "",
        # Monitoring module
        "src/monitoring/drift.py": "",
        "src/monitoring/performance.py": "",
        "src/monitoring/alerts.py": "",
        # Utils module
        "src/utils/config.py": "",
        "src/utils/io.py": "",
        "src/utils/logging.py": "",
    }

    # Create configuration files
    config_files = {
        "configs/global.yaml": """project_name: mlops-project
seed: 42
artifacts_dir: artifacts
model_registry: mlflow  # Options: mlflow, local, s3""",
        "configs/data.yaml": """raw_dir: data/raw
processed_dir: data/processed
train_split: 0.8
val_split: 0.1

dvc:
  remote: s3://your-bucket/dvc/store
  auto_push: true""",
        "configs/train.yaml": """model_type: xgboost  # or sklearn, lightgbm, etc.
hyperparameters:
  n_estimators: 100
  max_depth: 5
  learning_rate: 0.1

mlflow:
  experiment_name: ${project_name}
  run_name: null  # auto-generated if not specified
  tracking_uri: sqlite:///mlruns/mlflow.db
  registry_uri: sqlite:///mlruns/mlflow.db
  tags:
    framework: ${model_type}
    environment: development""",
        "configs/eval.yaml": """metrics:
  - accuracy
  - f1_score
  - precision
  - recall
  
thresholds:
  accuracy: 0.85
  f1_score: 0.80

mlflow:
  log_metrics: true
  log_artifacts: true""",
        "configs/infer.yaml": """model_uri: models:/iris-classifier/Production
batch_size: 100

api:
  host: 0.0.0.0
  port: 8080
  workers: 4

monitoring:
  enable_drift_detection: true
  drift_threshold: 0.1
  performance_window: 1000""",
    }

    # Create script files
    script_files = {
        "scripts/prep_data.py": "",
        "scripts/train.py": "",
        "scripts/evaluate.py": "",
        "scripts/predict.py": "",
    }

    # Create test files
    test_files = {
        "tests/__init__.py": "",
        "tests/conftest.py": """import pytest
import pandas as pd
from pathlib import Path

@pytest.fixture
def sample_data():
    \"\"\"Create sample data for testing\"\"\"
    return pd.DataFrame({
        'feature1': [1, 2, 3],
        'feature2': [4, 5, 6],
        'target': [0, 1, 0]
    })

@pytest.fixture
def model_artifacts_dir():
    \"\"\"Create temporary directory for model artifacts\"\"\"
    return Path("artifacts/models")""",
        "tests/test_data.py": """import pytest
from src.data.loaders import load_data
from src.data.split import split_data

def test_data_loading(sample_data):
    \"\"\"Test data loading functionality\"\"\"
    pass

def test_data_splitting(sample_data):
    \"\"\"Test train-test split functionality\"\"\"
    pass""",
        "tests/test_features.py": """import pytest
from src.features.preprocess import CustomPreprocessor

def test_preprocessor(sample_data):
    \"\"\"Test feature preprocessing\"\"\"
    pass""",
        "tests/test_models.py": """import pytest
import mlflow
from src.models.estimator import MLflowTrackingMixin
from src.models.registry import ModelRegistry

def test_model_training(sample_data):
    \"\"\"Test model training with MLflow tracking\"\"\"
    pass

def test_model_registry():
    \"\"\"Test model registry operations\"\"\"
    pass""",
        "tests/test_api.py": """import pytest
from fastapi.testclient import TestClient
from src.api.app import app

client = TestClient(app)

def test_health_check():
    \"\"\"Test API health check endpoint\"\"\"
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy\"""",
    }

    # Create deployment files
    deployment_files = {
        "docker/Dockerfile": "",
        "docker/start.sh": "",
        "ci_cd/github-actions.yml": "",
    }

    # Create root level files with some basic content
    root_files = {
        "README.md": "# ML/MLOps Project\n\nProduction-ready template for Machine Learning projects.",
        "requirements.txt": """# Core ML
scikit-learn>=1.3.0
pandas>=2.0.0
numpy>=1.24.0

# Experiment Tracking
mlflow>=2.8.0
wandb>=0.15.0

# Data/Model Versioning
dvc>=3.30.0
dvclive>=3.0.0

# API
fastapi>=0.104.0
uvicorn>=0.24.0
pydantic>=2.4.0

# Testing
pytest>=7.4.0
pytest-cov>=4.1.0

# Utilities
python-dotenv>=1.0.0
pyyaml>=6.0.1""",
        "setup.py": """from setuptools import setup, find_packages

setup(
    name="mlops-project",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "scikit-learn>=1.3.0",
        "pandas>=2.0.0",
        "mlflow>=2.8.0",
        "dvc>=3.30.0",
    ]
)""",
        "Makefile": """# Makefile for ML project

.PHONY: setup data train evaluate serve test track-experiments

setup:
	python -m venv .venv
	.venv/bin/pip install -e .
	dvc init

data:
	python scripts/prep_data.py
	dvc add data/raw data/processed
	dvc push

train:
	python scripts/train.py
	dvc add artifacts/models
	dvc push

evaluate:
	python scripts/evaluate.py

serve:
	uvicorn src.api.app:app --host 0.0.0.0 --port 8080

test:
	pytest tests/ -v --cov=src

track-experiments:
	mlflow ui --backend-store-uri sqlite:///mlruns/mlflow.db""",
        ".env.example": """# MLflow settings
MLFLOW_TRACKING_URI=sqlite:///mlruns/mlflow.db
MLFLOW_EXPERIMENT_NAME=default

# DVC settings
DVC_REMOTE_URL=s3://your-bucket/dvc/store
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key

# API settings
API_HOST=0.0.0.0
API_PORT=8080""",
        "dvc.yaml": """stages:
  prepare:
    cmd: python scripts/prep_data.py
    deps:
      - data/raw
      - scripts/prep_data.py
    outs:
      - data/processed
  
  train:
    cmd: python scripts/train.py
    deps:
      - data/processed
      - scripts/train.py
      - configs/train.yaml
    outs:
      - artifacts/models
    metrics:
      - artifacts/metrics/metrics.json
      
  evaluate:
    cmd: python scripts/evaluate.py
    deps:
      - artifacts/models
      - scripts/evaluate.py
    metrics:
      - artifacts/metrics/eval_metrics.json""",
        ".dvcignore": """# Add patterns of files dvc should ignore, which could improve
# the performance. Learn more at
# https://dvc.org/doc/user-guide/dvcignore
/venv
/.venv
/.git
/.pytest_cache
/__pycache__
*.pyc
.DS_Store""",
        ".gitignore": """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual Environment
.env
.venv
venv/
ENV/

# IDE
.idea/
.vscode/
*.swp
*.swo

# Project specific
data/raw/
data/interim/
data/processed/
artifacts/
mlruns/
notebooks/.ipynb_checkpoints/
.coverage
htmlcov/
""",
    }

    # Create all files
    all_files = {
        **src_files,
        **config_files,
        **script_files,
        **test_files,
        **deployment_files,
        **root_files,
    }

    for file_path, content in all_files.items():
        create_file(file_path, content)

    print("\n✅ Project structure setup complete!")
    print("\nNext steps:")
    print("1. Install dependencies: pip install -r requirements.txt")
    print("2. Update the README.md with project-specific information")
    print("3. Configure your .env file based on .env.example")
    print("4. Start developing your ML pipeline!")


if __name__ == "__main__":
    create_structure()
