import pandas as pd

# Load the dataset
df = pd.read_csv("books.csv")

# 1. Show first 5 rows
print("\n=== First 5 Rows ===")
print(df.head())

# 2. Shape (rows, columns)
print("\n=== Shape ===")
print(df.shape)

# 3. Data info (data types)
print("\n=== Info ===")
print(df.info())

# 4. Clean Price column (remove £, convert to number)
if "Price" in df.columns:
    df["Price"] = df["Price"].astype(str).str.replace("£", "").str.strip()
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# 5. Clean Rating column (convert text to numbers)
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}
if "Rating" in df.columns:
    df["Rating"] = df["Rating"].map(rating_map)

# 6. Stats for price
if "Price" in df.columns:
    print("\n=== Price Statistics ===")
    print(df["Price"].describe())

# 7. Stats for rating
if "Rating" in df.columns:
    print("\n=== Rating Statistics ===")
    print(df["Rating"].describe())

# 8. Missing values
print("\n=== Missing Values ===")
print(df.isna().sum())

# 9. Save cleaned version
df.to_csv("books_cleaned.csv", index=False)
print("\nCleaned file saved: books_cleaned.csv")
