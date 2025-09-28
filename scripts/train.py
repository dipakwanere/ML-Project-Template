from src.pipelines.train_pipeline import run
from src.utils.logging import setup_logging
import logging

if __name__ == "__main__":
    setup_logging("train.log")
    logger = logging.getLogger(__name__)
    logger.info("Starting training pipeline...")
    run()
    logger.info("Training pipeline completed")
