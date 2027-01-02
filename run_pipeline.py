
import logging
import subprocess
import sys
from pathlib import Path

# Project directory
PROJECT_ROOT = Path(__file__).resolve().parent

# Configure logging
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / "run_pipeline.log"),
        logging.StreamHandler()
    ]
)

def run_script(script_path):
    """Execute a Python script and stop if it fails."""
    full_path = PROJECT_ROOT / script_path

    logging.info("Starting: %s", script_path)

    subprocess.run(
        [sys.executable, str(full_path)],
        cwd=PROJECT_ROOT,
        check=True
    )

    logging.info("Completed: %s", script_path)


def main():
    """Run the complete FundScope analytics pipeline."""
    logging.info("=" * 60)
    logging.info("FundScope Pipeline Started")
    logging.info("=" * 60)

    try:
        run_script("scripts/etl_pipeline.py")
        run_script("scripts/compute_metrics.py")

        logging.info("FundScope Pipeline Completed Successfully!")

    except subprocess.CalledProcessError as error:
        logging.error("Pipeline failed. Exit code: %s", error.returncode)
        sys.exit(error.returncode)

    except Exception:
        logging.exception("Unexpected pipeline error")
        sys.exit(1)


if __name__ == "__main__":
    main()
