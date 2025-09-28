# ML Experiments

This directory contains all experimental work and research.

## Directory Structure
- `notebooks/`: Jupyter notebooks for experiments
- `models/`: Experimental model implementations
- `data/`: Experiment-specific datasets
- `configs/`: Experiment configurations
- `results/`: Experimental results and metrics
- `reports/`: Detailed experiment documentation

## Usage Guide

### 1. Starting a New Experiment
1. Create a new experiment configuration:
   ```bash
   cp configs/experiment_template.yaml configs/exp_001.yaml
   ```

2. Create a new experiment notebook:
   ```bash
   cp notebooks/experiment_template.ipynb notebooks/exp_001.ipynb
   ```

3. Update the configuration file with your experiment details

### 2. Using MLflow Tracking

```python
import mlflow

# Set the experiment
mlflow.set_experiment("experiment-001")

# Track your experiment
with mlflow.start_run():
    # Log parameters
    mlflow.log_params({
        "learning_rate": 0.01,
        "batch_size": 32
    })
    
    # Your training code here
    
    # Log metrics
    mlflow.log_metrics({
        "accuracy": 0.95,
        "loss": 0.1
    })
    
    # Log model
    mlflow.sklearn.log_model(model, "model")
```

### 3. Viewing Results
Start the MLflow UI:
```bash
mlflow ui
```
Then open http://localhost:5000 in your browser.

### 4. Best Practices
1. Always use a new experiment name for each new research direction
2. Log all hyperparameters and metrics
3. Save experiment configurations
4. Document your findings in reports/
5. Version your experiment data with DVC

### 5. Moving to Production
When an experiment is successful:
1. Clean up the code
2. Move core components to src/
3. Add tests
4. Update documentation
5. Create a pull request