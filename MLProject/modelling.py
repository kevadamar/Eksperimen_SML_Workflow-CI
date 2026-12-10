import argparse
import os

import mlflow
import pandas as pd
from sklearn.ensemble import RandomForestClassifier


def load(data_dir, name):
    df = pd.read_csv(os.path.join(data_dir, f"{name}.csv"))
    return df.drop(columns="target"), df["target"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--n_estimators", type=int, default=200)
    parser.add_argument("--max_depth", type=int, default=0, help="0 = tanpa batas")
    parser.add_argument("--data_dir", default="namadataset_preprocessing")
    args = parser.parse_args()

    X_train, y_train = load(args.data_dir, "train")
    X_test, y_test = load(args.data_dir, "test")

    mlflow.sklearn.autolog()
    # `mlflow run` sudah membuka run lewat MLFLOW_RUN_ID; start_run() melanjutkannya.
    with mlflow.start_run():
        model = RandomForestClassifier(
            n_estimators=args.n_estimators, max_depth=args.max_depth or None, random_state=42
        )
        model.fit(X_train, y_train)
        print("test accuracy:", model.score(X_test, y_test))
