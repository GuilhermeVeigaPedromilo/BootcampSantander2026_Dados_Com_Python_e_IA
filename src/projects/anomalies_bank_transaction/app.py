import pandas as pd
import numpy as np
import matplotlib.pyplot as mplt
import shap

from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.metrics import roc_auc_score, roc_curve
from sklearn.metrics import precision_recall_curve
from imblearn.over_sampling import SMOTE
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from xgboost import XGBClassifier
from sklearn.model_selection import GridSearchCV


import urllib

URL = "https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv"

print("\nVerifying Anomalies in Bank Transaction it's started\n")

try:
    df = pd.read_csv(URL)
    print("First 10 Top Rows")
    print(df.head(10))

    # Calculating the proportion of Class's values
    print("\n", df["Class"].value_counts(normalize=True))

    print("\nSettings and training the model...\n")

    # Giving more equilibrium between data with log to help the model
    df["Amout_log"] = np.log1p(df["Amount"])

    scaler = StandardScaler()

    df["Amount_scaled"] = scaler.fit_transform(df[["Amount"]])

    x = df.drop("Class", axis=1)
    y = df["Class"]

    # Training the model
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, stratify=y, test_size=0.3, random_state=42
    )

    model = LogisticRegression(max_iter=2500)
    model.fit(x_train, y_train)
    y_pred = model.predict(x_test)

    # Verifying metrics with a report
    print(classification_report(y_test, y_pred))

    # Calculating Roc Curve and generating a chart
    y_probs = model.predict_proba(x_test)[:,1]
    fpr, tpr, _ = roc_curve(y_test, y_probs)

    mplt.plot(fpr, tpr)
    mplt.title("ROC Curve")
    mplt.xlabel("False Positive Rate")
    mplt.ylabel("True Positive Rate")
    print("AUC of Roc Curve Chart: ", roc_auc_score(y_test, y_probs))

    # Calculate a precision recall curve and generate a chart that
    precision, recall, _ = precision_recall_curve(y_test, y_probs)
    mplt.plot(recall, precision)
    mplt.title("Roc (blue) and Precision-Recall (orange) Curve")
    mplt.xlabel("False Positive Rate (blue) & Recall (orange)")
    mplt.ylabel("Positive Positive Rate (blue) &  Precision (orange)")
    
    mplt.plot()
    mplt.show()

    # Data Balance

    # Undersampling -- Removing data of the bigger ocurrence
    anomalies = df[df["Class"] == 1]
    normals = df[df["Class"] == 0].sample(len(anomalies), random_state=42)

    # Oversampling -- Add artifctial data of the smaller ocurrence
    smote = SMOTE()

    x_res, y_res = smote.fit_resample(x, y)
    rf = RandomForestClassifier(
        n_estimators=50,
        max_depth=10,
        class_weight="balanced",
        n_jobs=1,
        random_state=42
    )

    rf.fit(x_train, y_train)
    y_pred_rf = rf.predict(x_test)

    print("\nMetrics report improved")
    print(classification_report(y_test, y_pred_rf))

    # Creating a pipeline to Standard Scaler and Logistic Regression
    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=2500))
    ])

    pipeline.fit(x_train, y_train)
    y_pred = pipeline.predict(x_test)

    threshold = 0.3

    y_pred_custom = (y_probs > threshold).astype(int)
    print("\nUpdating the metrics report:")
    print(classification_report(y_test, y_pred_custom))

    # Advance Model - XGBoost
    xgb = XGBClassifier(
        scale_pos_weight=10,
        use_label_encoder=False,
        evel_metrics="logloss"
    )

    xgb.fit(x_train, y_train)
    y_pred_xgb = xgb.predict(x_test)
    print("\nMetrics report afterward XGBoost")
    print(classification_report(y_test, y_pred_custom))

    # Verifying important variables
    importances = xgb.feature_importances_

    mplt.bar(range(len(importances)), importances)
    mplt.title("Important Variables")
    mplt.show()

    # Using hyper parameters
    param_grid = {
        "max_depth": [3, 5],
        "n_estimators": [50, 100]
    }

    grid = GridSearchCV(
        XGBClassifier(eval_metrics="logloss"),
        param_grid,
        scoring="recall",
        cv=3
    )

    grid.fit(x_train, y_train)
    print("Best model: ", grid.best_params_)

    # Using SHAP to know the impact of each variable on predict
    explainer = shap.Explainer(xgb)
    shap_values = explainer(x_test[:100])

    shap.plots.bar(shap_values)

except (urllib.error.HTTPError, FileNotFoundError) as e:
    print("\nError: dataset not found.")
    print(e)

finally:
    print("\nFunction has been finished.")