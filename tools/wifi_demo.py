"""Export held-out predictions from a trained wifi-tunja-smart-predictor checkout.

Run from that checkout after generating data and training:
python path/to/wifi_demo.py path/to/site/src/wifi.json
"""
import json
import sys
from pathlib import Path

import joblib
import pandas as pd


def main(target):
    frame = pd.read_csv("data/raw/wifi_tunja_public.csv", parse_dates=["timestamp"]).drop_duplicates()
    info = json.loads(Path("models/regression_metadata.json").read_text())
    names = json.loads(Path("models/classification_metadata.json").read_text())["feature_names"]
    test = frame[frame.timestamp >= info["test_period"]["start"]].copy()
    classifier = joblib.load("models/wifi_demand_classifier.joblib")
    regressor = joblib.load("models/wifi_demand_regressor.joblib")
    high = list(classifier.classes_).index("HIGH")
    test["predicted"] = regressor.predict(test[names])
    test["high"] = classifier.predict_proba(test[names])[:, high]
    test["day"] = test.is_weekend.map({0: "weekday", 1: "weekend"})
    zones = []
    for (zone, name), rows in test.groupby(["zone_id", "zone_name"]):
        days = {}
        for day, part in rows.groupby("day"):
            hours = part.groupby("hour").agg(p=("predicted", "mean"), a=("connections_next_hour", "mean"), h=("high", "mean"), n=("hour", "size"))
            hours = hours.reindex(range(24))
            days[day] = [None if pd.isna(r.n) else [round(r.p), round(r.a), round(r.h, 2), int(r.n)] for r in hours.itertuples()]
        zones.append({"id": zone, "name": name.replace("Synthetic ", ""), "days": days})
    payload = {"from": info["test_period"]["start"][:10], "to": info["test_period"]["end"][:10], "rows": len(test),
               "mae": round(info["test_metrics"]["mae"], 1), "r2": round(info["test_metrics"]["r2"], 3), "zones": zones}
    Path(target).write_text(json.dumps(payload, separators=(",", ":")) + "\n")
    print(len(test), len(zones), sum(x is None for z in zones for d in z["days"].values() for x in d), "empty hours")


if __name__ == "__main__":
    main(sys.argv[1])
