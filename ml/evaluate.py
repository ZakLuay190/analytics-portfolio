"""Classify UCI wine cultivars from 13 chemical measurements."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import sklearn
from sklearn.datasets import load_wine
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    ConfusionMatrixDisplay, accuracy_score, classification_report,
    confusion_matrix, f1_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

SEED = 42
ROOT = Path(__file__).resolve().parent


def main():
    wine = load_wine()
    x_train, x_test, y_train, y_test = train_test_split(
        wine.data, wine.target, test_size=0.25, stratify=wine.target, random_state=SEED
    )
    candidates = {
        "Majority baseline": DummyClassifier(strategy="most_frequent"),
        "Logistic regression": make_pipeline(
            StandardScaler(), LogisticRegression(max_iter=2000, random_state=SEED)
        ),
        "Random forest": RandomForestClassifier(n_estimators=300, random_state=SEED),
    }
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
    scores = {}
    for name, estimator in candidates.items():
        folds = cross_val_score(estimator, x_train, y_train, cv=cv, scoring="f1_macro")
        scores[name] = {
            "fold_macro_f1": folds.tolist(),
            "mean_macro_f1": float(folds.mean()),
            "sd_macro_f1": float(folds.std()),
        }

    winner = max(scores, key=lambda name: scores[name]["mean_macro_f1"])
    labels = list(range(len(wine.target_names)))
    holdout = {}
    for name in dict.fromkeys([winner, "Majority baseline"]):
        predictions = candidates[name].fit(x_train, y_train).predict(x_test)
        matrix = confusion_matrix(y_test, predictions, labels=labels)
        holdout[name] = {
            "correct_predictions": int(np.trace(matrix)),
            "accuracy": accuracy_score(y_test, predictions),
            "macro_f1": f1_score(y_test, predictions, average="macro"),
            "confusion_matrix": matrix.tolist(),
            "per_class": classification_report(
                y_test, predictions, labels=labels, target_names=wine.target_names,
                output_dict=True, zero_division=0,
            ),
        }
        if name == winner:
            fig, ax = plt.subplots(figsize=(5.2, 4.5), layout="constrained")
            ConfusionMatrixDisplay(matrix, display_labels=["Cultivar 1", "Cultivar 2", "Cultivar 3"]).plot(
                ax=ax, cmap="Blues", colorbar=False
            )
            ax.set_title(f"{winner} | {len(y_test)} held-out wines")
            fig.savefig(ROOT / "confusion-matrix.png", dpi=160)
            plt.close(fig)

    results = {
        "random_seed": SEED,
        "scikit_learn_version": sklearn.__version__,
        "training_rows": len(y_train),
        "test_rows": len(y_test),
        "training_cross_validation": scores,
        "selected_model": winner,
        "holdout": holdout,
    }
    (ROOT / "metrics.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
