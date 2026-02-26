import argparse
import pandas as pd
import numpy as np
import yaml
import json
import time
import logging
import os
import sys


def setup_logger(log_file):
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def load_config(config_path):
    if not os.path.exists(config_path):
        raise FileNotFoundError("Config file not found")

    with open(config_path, "r") as f:
        config = yaml.safe_load(f)

    if not all(k in config for k in ["seed", "window", "version"]):
        raise ValueError("Invalid config structure")

    return config

def load_data(input_path):
    if not os.path.exists(input_path):
        raise FileNotFoundError("Input file not found")

    df = pd.read_csv(input_path, sep=",", engine="python", quoting=3)

    if df.empty:
        raise ValueError("Input CSV is empty")

    df.columns = [col.lower().strip() for col in df.columns]

    if "close" not in df.columns:
        raise ValueError(f"Missing required column: close | Found columns: {df.columns.tolist()}")

    return df

def main(args):
    start_time = time.time()

    try:
        setup_logger(args.log_file)
        logging.info("Job started")

        # Load config
        config = load_config(args.config)
        seed = config["seed"]
        window = config["window"]
        version = config["version"]

        np.random.seed(seed)
        logging.info(f"Config loaded: seed={seed}, window={window}, version={version}")

        # Load data
        df = load_data(args.input)
        logging.info(f"Data loaded: {len(df)} rows")

        # Rolling mean
        df["rolling_mean"] = df["close"].rolling(window=window).mean()
        logging.info(f"Rolling mean calculated with window={window}")

        # Signal generation
        df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)
        df["signal"] = df["signal"].fillna(0)
        logging.info("Signals generated")

        # Metrics
        rows_processed = len(df)
        signal_rate = df["signal"].mean()

        latency_ms = int((time.time() - start_time) * 1000)

        result = {
            "version": version,
            "rows_processed": rows_processed,
            "metric": "signal_rate",
            "value": round(signal_rate, 4),
            "latency_ms": latency_ms,
            "seed": seed,
            "status": "success"
        }

        # Save JSON
        with open(args.output, "w") as f:
            json.dump(result, f, indent=2)

        logging.info(f"Metrics: signal_rate={signal_rate}, rows_processed={rows_processed}")
        logging.info(f"Job completed successfully in {latency_ms}ms")

        print(json.dumps(result, indent=2))
        sys.exit(0)

    except Exception as e:
        error_result = {
            "version": "v1",
            "status": "error",
            "error_message": str(e)
        }

        with open(args.output, "w") as f:
            json.dump(error_result, f, indent=2)

        logging.error(str(e))
        print(json.dumps(error_result, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True)

    args = parser.parse_args()
    main(args)