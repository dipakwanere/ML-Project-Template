# ML/MLOps Project Template

This repository provides a production-ready template for Machine Learning and MLOps projects. It follows best practices for project organization, code structure, and deployment workflows.

## Project Structure

```
project/
├── src/                   # Source code
│   ├── data/             # Data loading and processing
│   ├── features/         # Feature engineering
│   ├── models/           # Model training and evaluation
│   ├── pipelines/        # Training and inference pipelines
│   ├── api/             # FastAPI service
│   ├── monitoring/      # Model monitoring and drift detection
│   └── utils/           # Shared utilities
│
├── configs/              # Configuration files
│   ├── global.yaml      # Project-wide settings
│   ├── data.yaml        # Data processing configuration
│   ├── train.yaml       # Training parameters
│   ├── eval.yaml        # Evaluation settings
│   └── infer.yaml       # Inference service configuration
│
├── data/                # Data files (small samples only)
│   ├── raw/            # Original data
│   ├── interim/        # Intermediate processing
│   └── processed/      # Final processed data
│
├── artifacts/           # Model artifacts and outputs
│   ├── models/         # Saved models
│   ├── metrics/        # Performance metrics
│   └── logs/           # Application logs
│
├── notebooks/          # Jupyter notebooks for analysis
├── tests/             # Unit and integration tests
├── scripts/           # Utility scripts
├── docker/            # Dockerfile and container scripts
└── ci_cd/            # CI/CD configuration
```

## Getting Started

### Prerequisites

- Python 3.11+
- Docker (for containerization)
- Make (optional, for using Makefile commands)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <project-name>
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/Mac
   # or
   .venv\Scripts\activate     # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Usage

1. Prepare the data:
   ```bash
   python scripts/prep_data.py
   ```

2. Train the model:
   ```bash
   python scripts/train.py
   ```

3. Start the API service:
   ```bash
   uvicorn src.api.app:app --host 0.0.0.0 --port 8080
   ```

4. Make predictions:
   ```bash
   curl -X POST "http://localhost:8080/predict" \
        -H "Content-Type: application/json" \
        -d '{"sepal_length":5.1,"sepal_width":3.5,"petal_length":1.4,"petal_width":0.2}'
   ```

### Docker Support

Build and run the containerized application:

```bash
docker build -t iris-mlops -f docker/Dockerfile .
docker run -p 8080:8080 iris-mlops
```

## Development

### Code Quality

The project uses:
- Black for code formatting
- isort for import sorting
- flake8 for linting
- pytest for testing

Run tests:
```bash
pytest tests/ -v
```

### CI/CD Pipeline

The GitHub Actions workflow includes:
1. Code quality checks (formatting, linting)
2. Unit tests
3. Docker image building and pushing

## Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.
