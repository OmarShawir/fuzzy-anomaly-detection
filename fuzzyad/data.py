"""Loading KDDTrain+ and the 80/20 stratified training/validation split."""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

COLUMNS = ["duration", "protocol_type", "service", "flag", "src_bytes", "dst_bytes", "land",
           "wrong_fragment", "urgent", "hot", "num_failed_logins", "logged_in", "num_compromised",
           "root_shell", "su_attempted", "num_root", "num_file_creations", "num_shells",
           "num_access_files", "num_outbound_cmds", "is_host_login", "is_guest_login", "count",
           "srv_count", "serror_rate", "srv_serror_rate", "rerror_rate", "srv_rerror_rate",
           "same_srv_rate", "diff_srv_rate", "srv_diff_host_rate", "dst_host_count",
           "dst_host_srv_count", "dst_host_same_srv_rate", "dst_host_diff_srv_rate",
           "dst_host_same_src_port_rate", "dst_host_srv_diff_host_rate", "dst_host_serror_rate",
           "dst_host_srv_serror_rate", "dst_host_rerror_rate", "dst_host_srv_rerror_rate",
           "label", "difficulty"]
SEED = 42


def load_train(path):
    """Load KDDTrain+. Refuses KDDTest+ so it cannot slip into tuning (NFR-4)."""
    path = Path(path)
    if "test" in path.name.lower():
        raise ValueError("KDDTest+ must not be used for development (NFR-4).")
    df = pd.read_csv(path, names=COLUMNS)
    df["y"] = (df["label"] != "normal").astype(int)
    return df


def split(df):
    """80% training, 20% validation, stratified on the normal/attack label, seed 42."""
    train, valid = train_test_split(df, test_size=0.2, stratify=df["y"], random_state=SEED)
    return train.copy(), valid.copy()


class Scaler:
    """FR-3: log scale, clip at the training 99.9th percentile, min-max scale; fitted on training only."""

    def fit(self, train):
        self.log_max = {c: float(np.log1p(train[c].quantile(0.999)))
                        for c in ("duration", "src_bytes", "dst_bytes")}
        self.protocol_risk = train.groupby("protocol_type")["y"].mean().to_dict()
        return self

    def transform(self, df):
        out = pd.DataFrame(index=df.index)
        for c in ("duration", "src_bytes", "dst_bytes"):
            out[c] = np.clip(np.log1p(df[c]), 0, self.log_max[c]) / self.log_max[c]
        out["error_rate"] = df[["serror_rate", "rerror_rate"]].max(axis=1)
        out["protocol_risk"] = df["protocol_type"].map(self.protocol_risk).fillna(0.5)
        return out
