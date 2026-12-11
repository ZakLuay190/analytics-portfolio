# Wine cultivar classification

Can a classifier distinguish three wine cultivars using 13 chemical measurements? This project uses the [UCI Wine dataset](https://archive.ics.uci.edu/dataset/109/wine), loaded through [scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_wine.html). It contains 178 samples.

## Results

| Candidate | Mean training CV macro F1 | Held-out accuracy |
| --- | ---: | ---: |
| Majority-class baseline | 18.99% | 40.00% (18/45) |
| Logistic regression | 97.77% | — |
| Random forest | 98.54% | **100.00% (45/45)** |

The 75/25 split was stratified with random seed 42. The script selected the model by mean macro F1 across five stratified folds on the 133 training rows. Scaling for logistic regression runs inside its pipeline, so each fold fits its own scaler. The script then refits the selected model on all training rows and evaluates it alongside the baseline on the held-out set. The random forest's held-out macro F1 was 1.00.

![Random forest confusion matrix on the held-out set](confusion-matrix.png)

The 45-sample test result measures performance on this split of one small dataset. Generalization to other producers, regions or vintages would require independent validation.

## Reproduce

With Python 3.11, run from this directory:

```bash
python -m pip install -r requirements.txt
python evaluate.py
```

The script writes [metrics.json](metrics.json) and the confusion matrix PNG beside itself.
