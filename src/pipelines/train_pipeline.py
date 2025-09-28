import yaml
import json
from pathlib import Path
import logging
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score
import xgboost as xgb
import pandas as pd
import mlflow

logger = logging.getLogger(__name__)


def load_configs():
    """Load all required configuration files."""
    cfg_train = yaml.safe_load(open("configs/train.yaml"))
    cfg_data = yaml.safe_load(open("configs/data.yaml"))
    cfg_global = yaml.safe_load(open("configs/global.yaml"))
    return cfg_train, cfg_data, cfg_global


def load_data(data_path):
    """Load the dataset from processed directory."""
    logger.info(f"Loading data from {data_path}")
    df = pd.read_csv(data_path)
    X = df.drop("target", axis=1)
    y = df["target"]
    return X, y


def train_model(X_train, y_train, model_params):
    """Train the XGBoost model."""
    logger.info("Training XGBoost model...")
    model = xgb.XGBClassifier(**model_params)
    model.fit(X_train, y_train)
    return model


def evaluate_model(model, X_val, y_val):
    """Evaluate model and compute metrics."""
    predictions = model.predict(X_val)
    metrics = {
        "accuracy": float(accuracy_score(y_val, predictions)),
        "f1_macro": float(f1_score(y_val, predictions, average="macro")),
    }
    logger.info(f"Validation metrics: {metrics}")
    return metrics


def save_artifacts(model, metrics, artifact_dir):
    """Save model and metrics to artifacts directory."""
    # Create directories if they don't exist
    model_dir = Path(artifact_dir) / "models"
    metrics_dir = Path(artifact_dir) / "metrics"
    model_dir.mkdir(parents=True, exist_ok=True)
    metrics_dir.mkdir(parents=True, exist_ok=True)

    # Save model
    model_path = model_dir / "iris_xgb.json"
    model.save_model(model_path)
    logger.info(f"Model saved to {model_path}")

    # Save metrics
    metrics_path = metrics_dir / "eval.json"
    with open(metrics_path, "w") as f:
        json.dump(metrics, f, indent=2)
    logger.info(f"Metrics saved to {metrics_path}")


def run():
    """Run the complete training pipeline."""
    # Load configurations
    cfg_train, cfg_data, cfg_global = load_configs()

    # Set up MLflow
    mlflow.set_tracking_uri("mlruns")
    mlflow.set_experiment(cfg_global["project_name"])

    # Load data
    data_path = Path(cfg_data["processed_dir"]) / "iris" / "dataset.csv"
    X, y = load_data(data_path)

    # Split data
    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=1 - cfg_data["train_split"], random_state=cfg_global["seed"]
    )

    with mlflow.start_run():
        # Log parameters
        mlflow.log_params(cfg_train["hyperparams"])

        # Train model
        model = train_model(X_train, y_train, cfg_train["hyperparams"])

        # Evaluate model
        metrics = evaluate_model(model, X_val, y_val)

        # Log metrics
        mlflow.log_metrics(metrics)

        # Save artifacts
        save_artifacts(model, metrics, cfg_global["artifacts_dir"])

        # Log model
        mlflow.xgboost.log_model(model, "model")
