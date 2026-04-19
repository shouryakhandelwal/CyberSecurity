import joblib
import pandas as pd
import re
from urllib.parse import urlparse

# -----------------------------
# Load Model
# -----------------------------
model = joblib.load("phishing_model.pkl")

# -----------------------------
# Load Dataset (for feature names)
# -----------------------------
df = pd.read_csv("ph.csv")
feature_names = df.drop("Result", axis=1).columns


# -----------------------------
# Feature Extraction (FIXED)
# -----------------------------
def extract_features(url):
    parsed = urlparse(url)
    domain = parsed.netloc

    # Create all features = 0
    feature_dict = {col: 0 for col in feature_names}

    # -----------------------------
    # STRONG PHISHING SIGNALS
    # -----------------------------

    # IP Address
    if re.search(r'(\d{1,3}\.){3}\d{1,3}', domain):
        if 'having_IP_Address' in feature_dict:
            feature_dict['having_IP_Address'] = 1

    # Long URL
    if len(url) > 60:
        if 'URL_Length' in feature_dict:
            feature_dict['URL_Length'] = 1

    # URL Shortener
    if any(x in url for x in ['bit.ly', 'tinyurl', 'goo.gl']):
        if 'Shortining_Service' in feature_dict:
            feature_dict['Shortining_Service'] = 1

    # @ symbol
    if "@" in url:
        if 'having_At_Symbol' in feature_dict:
            feature_dict['having_At_Symbol'] = 1

    # Double slash redirect
    if url.count("//") > 1:
        if 'double_slash_redirecting' in feature_dict:
            feature_dict['double_slash_redirecting'] = 1

    # Dash in domain
    if "-" in domain:
        if 'Prefix_Suffix' in feature_dict:
            feature_dict['Prefix_Suffix'] = 1

    # Subdomains
    if domain.count('.') > 2:
        if 'having_Sub_Domain' in feature_dict:
            feature_dict['having_Sub_Domain'] = 1

    # HTTPS check
    if 'SSLfinal_State' in feature_dict:
        feature_dict['SSLfinal_State'] = 1 if parsed.scheme == "https" else 0

    # Suspicious keywords (VERY IMPORTANT)
    if any(word in url.lower() for word in ['login', 'verify', 'secure', 'account', 'bank', 'update', 'free']):
        if 'Request_URL' in feature_dict:
            feature_dict['Request_URL'] = 1

    # Numbers in domain
    if any(char.isdigit() for char in domain):
        if 'URL_of_Anchor' in feature_dict:
            feature_dict['URL_of_Anchor'] = 1

    # -----------------------------
    # Convert to correct order
    # -----------------------------
    return [feature_dict[col] for col in feature_names]


# -----------------------------
# USER INPUT LOOP
# -----------------------------
while True:
    url = input("\nEnter URL (or type 'exit'): ")

    if url.lower() == "exit":
        break

    try:
        features = extract_features(url)

        sample_df = pd.DataFrame([features], columns=feature_names)

        prediction = model.predict(sample_df)

        if prediction[0] == 1:
            print("⚠️ Phishing Website")
        else:
            print("✅ Legitimate Website")

    except Exception as e:
        print("Error:", e)