import mlflow
import yaml
from pathlib import Path
from typing import Dict, Any, Optional

class ExperimentModel:
    """Base class for experimental models with MLflow tracking."""
    
    def __init__(self, config_path: str):
        """Initialize experiment model.
        
        Args:
            config_path: Path to experiment configuration file
        """
        self.config = self._load_config(config_path)
        self.model = None
        self._setup_mlflow()
    
    def _load_config(self, config_path: str) -> Dict[str, Any]:
        """Load experiment configuration."""
        with open(config_path) as f:
            return yaml.safe_load(f)
    
    def _setup_mlflow(self) -> None:
        """Set up MLflow tracking."""
        mlflow.set_experiment(self.config['mlflow']['experiment_name'])
    
    def train(self, X_train, y_train, X_val=None, y_val=None):
        """Train model with MLflow tracking."""
        with mlflow.start_run(run_name=self.config['mlflow']['run_name']):
            # Log parameters
            mlflow.log_params(self.config['model']['hyperparameters'])
            
            # Train model
            self._train_model(X_train, y_train, X_val, y_val)
            
            # Log metrics
            metrics = self._calculate_metrics(X_val, y_val)
            mlflow.log_metrics(metrics)
            
            # Log model
            self._log_model()
    
    def _train_model(self, X_train, y_train, X_val, y_val):
        """Implement model training logic."""
        raise NotImplementedError("Implement training logic in subclass")
    
    def _calculate_metrics(self, X, y) -> Dict[str, float]:
        """Calculate model metrics."""
        raise NotImplementedError("Implement metric calculation in subclass")
    
    def _log_model(self):
        """Log model to MLflow."""
        raise NotImplementedError("Implement model logging in subclass")
    
    def predict(self, X):
        """Make predictions using trained model."""
        if self.model is None:
            raise ValueError("Model not trained yet")
        return self.model.predict(X)

class RandomForestExperiment(ExperimentModel):
    """Random Forest experiment implementation."""
    
    def _train_model(self, X_train, y_train, X_val=None, y_val=None):
        """Train Random Forest model."""
        from sklearn.ensemble import RandomForestClassifier
        
        self.model = RandomForestClassifier(
            **self.config['model']['hyperparameters']
        )
        self.model.fit(X_train, y_train)
    
    def _calculate_metrics(self, X, y) -> Dict[str, float]:
        """Calculate classification metrics."""
        from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
        
        predictions = self.predict(X)
        return {
            'accuracy': accuracy_score(y, predictions),
            'precision': precision_score(y, predictions, average='weighted'),
            'recall': recall_score(y, predictions, average='weighted'),
            'f1': f1_score(y, predictions, average='weighted')
        }
    
    def _log_model(self):
        """Log Random Forest model to MLflow."""
        mlflow.sklearn.log_model(self.model, 'model')
