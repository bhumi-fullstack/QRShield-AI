
import pandas as pd
from utils.feature_extraction import extract_features

print("Loading original dataset...")

df = pd.read_csv("dataset/phishing_urls.csv")

print("Extracting updated 18 features...")

features = df["url"].apply(extract_features)

features_df = pd.DataFrame(features.tolist())

# Add original labels
features_df["label"] = df["label"]

# Save updated dataset
features_df.to_csv(
    "dataset/extracted_features.csv",
    index=False
)

print("\nUpdated feature extraction completed!")

print("Total URLs:", len(features_df))
print("Total features:", len(features_df.columns) - 1)

print("\nFeature names:")
print(features_df.columns.tolist())

print("\nLabel Distribution:")
print(features_df["label"].value_counts())

print("\nDataset saved successfully!")
