import pandas as pd

csv_file_path = "housing_data.csv"
print(f"Loading data from: {csv_file_path}")
try:
    df = pd.read_csv(csv_file_path)
    print("\nDataset loaded successfully!")
    print("\nFirst 5 rows of the dataset:")
    print(df.head())
    print("\nDataset Information:")
    df.info()
    print("\nMissing Values:")
    print(df.isnull().sum())
    df = df.dropna()
    print("\nDataset cleaned successfully!")
    print("\nFiltered Data (House Value > 200000):")
    filtered_df = df[df["median_house_value"] > 200000]
    print(filtered_df.head())
    print("\nAverage House Value by Housing Median Age:")
    grouped_df = (df.groupby("housing_median_age")["median_house_value"].mean().sort_values(ascending=False))
    print(grouped_df.head())
    print("\nDescriptive Statistics:")
    print(df.describe())
    print("\n--- Insights ---")
    print(f"Total Records: {len(df)}")
    print(f"Average House Value: {df['median_house_value'].mean():.2f}")
    print(f"Maximum House Value: {df['median_house_value'].max():.2f}")
    print(f"Minimum House Value: {df['median_house_value'].min():.2f}")
except FileNotFoundError:
    print(f"Error: The file '{csv_file_path}' was not found.")
except Exception as e:
    print(f"An error occurred while loading the dataset: {e}")