from sklearn.datasets import load_iris
import pandas as pd
from pathlib import Path
import yaml
import logging
from src.utils.logging import setup_logging

# Set up logging
setup_logging()
logger = logging.getLogger(__name__)


def main():
    # Load configuration
    cfg = yaml.safe_load(open("configs/data.yaml"))

    # Load Iris dataset
    logger.info("Loading Iris dataset...")
    X, y = load_iris(return_X_y=True, as_frame=True)
    df = X.copy()
    df["target"] = y

    # Create output directory
    out = Path(cfg["processed_dir"]) / "iris"
    out.mkdir(parents=True, exist_ok=True)

    # Save dataset
    output_path = out / "dataset.csv"
    df.to_csv(output_path, index=False)
    logger.info(f"Saved dataset to {output_path}")


if __name__ == "__main__":
    main()
