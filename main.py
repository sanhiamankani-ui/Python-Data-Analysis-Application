import os
import requests
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

DATA_FILE = "student_performance.csv"
OUTPUT_DIR = "reports"


def load_dataset(file_path):
    """Load a CSV dataset into a Pandas DataFrame."""
    try:
        data = pd.read_csv(file_path)
        print("Dataset loaded successfully.")
        return data
    except FileNotFoundError:
        print("Dataset file not found:", file_path)
        return None


def clean_dataset(data):
    """Remove duplicates and fill missing values."""
    data = data.copy().drop_duplicates()

    numeric_columns = data.select_dtypes(include=np.number).columns
    for column in numeric_columns:
        data[column] = data[column].fillna(data[column].median())

    text_columns = data.select_dtypes(include="object").columns
    for column in text_columns:
        if data[column].isnull().any():
            data[column] = data[column].fillna(data[column].mode()[0])

    return data


def analyze_dataset(data):
    """Show useful statistics and filter high-performing students."""
    print("\nDataset shape:", data.shape)
    print("\nSummary:")
    print(data.describe())

    marks = data["Marks"].to_numpy()
    print("\nAverage marks:", round(np.mean(marks), 2))
    print("Highest marks:", np.max(marks))
    print("Lowest marks:", np.min(marks))
    print("Standard deviation:", round(np.std(marks), 2))

    high_performers = data[data["Marks"] >= 80]
    print("\nStudents scoring 80 or above:")
    print(high_performers[["Name", "Course", "Marks"]])

    print("\nCourse-wise average marks:")
    print(data.groupby("Course")["Marks"].mean().round(2))
    return high_performers


def create_visualizations(data):
    """Create charts using Matplotlib and Seaborn."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(10, 5))
    sns.barplot(data=data, x="Name", y="Marks")
    plt.title("Student Marks")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "student_marks.png"))
    plt.show()
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=data, x="Study_Hours", y="Marks", hue="Course", s=100)
    plt.title("Study Hours vs Marks")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "study_hours_vs_marks.png"))
    plt.show()
    plt.close()

    numeric_data = data.select_dtypes(include=np.number)
    plt.figure(figsize=(7, 5))
    sns.heatmap(numeric_data.corr(), annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "correlation_heatmap.png"))
    plt.show()
    plt.close()


def fetch_api_data():
    """Get JSON data from a public REST API."""
    url = "https://jsonplaceholder.typicode.com/posts"
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        posts = response.json()
        api_data = pd.DataFrame(posts)
        print("\nAPI data preview:")
        print(api_data[["userId", "id", "title"]].head())
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        api_data.to_csv(os.path.join(OUTPUT_DIR, "api_posts.csv"), index=False)
        return api_data
    except requests.exceptions.RequestException as error:
        print("API request failed:", error)
        return None


def generate_report(data, high_performers):
    """Save a text report of the analysis."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    report = f"""STUDENT PERFORMANCE ANALYSIS REPORT
===================================
Total students: {len(data)}
Average marks: {data['Marks'].mean():.2f}
Highest marks: {data['Marks'].max():.2f}
Lowest marks: {data['Marks'].min():.2f}
Students scoring 80 or above: {len(high_performers)}

Course-wise average marks:
{data.groupby('Course')['Marks'].mean().round(2).to_string()}
"""
    with open(os.path.join(OUTPUT_DIR, "analysis_report.txt"), "w", encoding="utf-8") as file:
        file.write(report)
    data.to_csv(os.path.join(OUTPUT_DIR, "cleaned_student_data.csv"), index=False)
    print("\nReport generated in the reports folder.")


def main():
    data = load_dataset(DATA_FILE)
    if data is None:
        return

    print("\nOriginal data:")
    print(data.head())

    cleaned_data = clean_dataset(data)
    high_performers = analyze_dataset(cleaned_data)
    create_visualizations(cleaned_data)
    fetch_api_data()
    generate_report(cleaned_data, high_performers)
    print("\nData analysis application completed.")


if __name__ == "__main__":
    main()
