"""Reproducible logistic-regression teaching example on synthetic data only."""
import argparse
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def train(seed: int = 403):
    X, y = make_classification(n_samples=1200, n_features=8, n_informative=5,
        n_redundant=1, weights=[0.78, 0.22], class_sep=0.8, random_state=seed)
    x_train, x_test, y_train, y_test = train_test_split(X, y, test_size=0.25,
        random_state=seed, stratify=y)
    model = make_pipeline(StandardScaler(), LogisticRegression(class_weight='balanced', max_iter=1000, random_state=seed))
    model.fit(x_train, y_train)
    return model, x_test, y_test


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--seed', type=int, default=403)
    args = p.parse_args()
    model, X, y = train(args.seed)
    probabilities = model.predict_proba(X)[:, 1]
    print('SYNTHETIC DATA ONLY — not validated for real customers or fraud decisions.\n')
    print(classification_report(y, model.predict(X), target_names=['routine', 'review'], zero_division=0))
    print(f'ROC AUC: {roc_auc_score(y, probabilities):.3f}')

if __name__ == '__main__': main()
