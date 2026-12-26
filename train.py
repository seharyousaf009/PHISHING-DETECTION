"""Train the phishing URL model on hostnames only.

Why hostname only: in PhiUSIIL every legitimate URL is https://www.<domain> with
no path, so scheme, 'www.' and path reveal the label and do not generalise.

Usage: python train.py PhiUSIIL_Phishing_URL_Dataset.csv
"""
import sys
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import GroupShuffleSplit
from sklearn.pipeline import make_pipeline

from url_utils import get_host, site_of

data = pd.read_csv(sys.argv[1], usecols=["URL", "label"])
data["host"] = data["URL"].map(get_host)
data = data[data["host"] != ""].drop_duplicates("host")
y = (data["label"] == 0).astype(int)          # 1 = phishing

# The same site never appears in both train and test.
split = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
train, test = next(split.split(data, y, groups=data["host"].map(site_of)))

model = make_pipeline(
    TfidfVectorizer(analyzer="char", ngram_range=(2, 4), min_df=5,
                    max_features=60000, sublinear_tf=True),
    LogisticRegression(C=4, max_iter=2000, class_weight="balanced"),
)
model.fit(data["host"].iloc[train], y.iloc[train])
pred = model.predict(data["host"].iloc[test])

print("Unique hostnames:", len(data))
print(classification_report(y.iloc[test], pred,
                            target_names=["legitimate", "phishing"], digits=3))
print(confusion_matrix(y.iloc[test], pred))
joblib.dump(model, "phishing_model.pkl", compress=3)
