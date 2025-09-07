
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest

def load_data_preview(file):
    df = pd.read_csv(file)
    return df

def detect_anomalies(df):
    df = df.copy()
    clf = IsolationForest(contamination=0.05, random_state=42)
    df['AnomalyFlag'] = clf.fit_predict(df[['MonthlyConsumption']])
    df['AnomalyFlag'] = df['AnomalyFlag'] == -1
    return df

def compute_replacement_recommendations(df):
    df = df.copy()
    df['ReplaceMeter'] = df['MonthlyConsumption'] < 5
    return df
