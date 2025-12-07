import pandas as pd
import requests
import json
import matplotlib.pyplot as plt

# --- AUTOMATED PHARMACOVIGILANCE PIPELINE ---
# Target: OpenFDA API
# Drug: Doxorubicin (Chemotherapy)

def fetch_fda_data(drug_name, limit=1000):
    """
    Fetches adverse event reports from OpenFDA API.
    """
    url = f'https://api.fda.gov/drug/event.json?search=patient.drug.medicinalproduct:{drug_name}&limit={limit}'
    response = requests.get(url)
    data = response.json()
    return data['results']

# 1. Extraction Phase
print("Connecting to OpenFDA API...")
reports = fetch_fda_data("Doxorubicin")
print(f"Successfully retrieved {len(reports)} adverse event records.")

# 2. Cleaning Phase (Mapping Medical Terms)
# Converting JSON to Structured DataFrame for Analysis
df_clean = pd.json_normalize(reports)
print("Data structure standardized. Ready for Statistical Audit.")
