import pandas as pd

# Read positive dataset
positive_df = pd.read_csv("positive_clean.csv")

# Read negative dataset
negative_df = pd.read_csv("negative_clean.csv")

# Combine them vertically
combined_df = pd.concat(
    [positive_df, negative_df],
    ignore_index=True
)

# Save combined file
combined_df.to_csv(
    "combined_scores.csv",
    index=False
)

print(combined_df.head())

print("\nTotal sequences:", len(combined_df))

print("\nCombined file saved as combined_scores.csv")