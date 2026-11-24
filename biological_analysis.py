#print("Welcome to Biological Data Analysis!")
import os

os.makedirs("Graphs", exist_ok=True)
import pandas as pd

# import the biological dataset
data = pd.read_excel("Biological_Data_Analytics.xlsx", sheet_name="Raw data")

#Display the first five rows
print(data.head())
print(data.shape)
print(data.columns)
print(data.info())
print("Missing values in each column:")
print(data.isnull().sum())
print("Number of duplicate rows:")
print(data.duplicated().sum())
print("Dataset column details")
for column in data.columns:
    print(column, ":", data[column].dtype)
print("\nNumerical columns:")
print(data.select_dtypes(include="number").columns)
print("\nDescriptive Statistics:")
print(data.describe())
print("\nCategorical Data Analysis:")

categorical_columns = data.select_dtypes(include=["object", "category"]).columns

for column in categorical_columns:
    print("\n", column)
    print(data[column].value_counts())
    print("All dataset columns:")
print(data.columns.tolist())
#
print(data.columns.tolist())
summary = data.groupby(
    ["Extract ID", "Bacterial species", "concentration"]
)["Zone of Inhibition"].agg(
    ["count", "mean", "std"]
)

print("\nBiological Analysis Summary:")
print(summary)
summary.to_csv("Biological_Analysis_Summary.csv")

print("Biological summary saved successfully!")
print("\nAvailable concentrations:")

print(data["concentration"].unique())
import os
import matplotlib.pyplot as plt

# Create folder to save graphs
os.makedirs("Graphs", exist_ok=True)

print("Preparing biological data visualization...")

# Calculate mean zone of inhibition for each concentration
graph_data = data.groupby(
    ["Extract ID", "Bacterial species", "concentration"]
)["Zone of Inhibition"].mean().reset_index()

print("Generating and saving concentration graphs...")

# Generate and save individual graphs
for (extract, bacteria), group in graph_data.groupby(
    ["Extract ID", "Bacterial species"]
):

    plt.figure(figsize=(8, 5))

    plt.bar(
        group["concentration"].astype(str),
        group["Zone of Inhibition"]
    )

    plt.xlabel("Concentration")
    plt.ylabel("Mean Zone of Inhibition (mm)")
    plt.title("{} - {}".format(extract, bacteria))

    plt.tight_layout()

    # Create filename
    filename = "Graphs/{}_{}.png".format(
        extract,
        str(bacteria).replace(" ", "_")
    )

    # Save graph
    plt.savefig(
        filename,
        dpi=300,
        bbox_inches="tight"
    )

    # Close graph
    plt.close()

print("All individual graphs saved successfully!")

# Display total number of graphs
total_graphs = graph_data.groupby(
    ["Extract ID", "Bacterial species"]
).ngroups

print("Total number of graphs:", total_graphs)

