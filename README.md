# Python-Data-Analysis-Application
## Project Description
This project analyzes a sample student performance dataset. It loads and cleans data, calculates statistics, creates charts, consumes a public REST API, and generates a report.

## Features
- Load CSV data using Pandas
- Clean missing values and duplicate rows
- Use NumPy for calculations
- Filter students and calculate course averages
- Create charts using Matplotlib and Seaborn
- Consume a REST API and process JSON data
- Export cleaned data and an analysis report

## Libraries
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Requests

## Files
- `main.py` - Main Python application
- `student_performance.csv` - Sample dataset
- `Python_Data_Analysis.ipynb` - Google Colab notebook
- `requirements.txt` - Required libraries

## Run Locally
Install the libraries:

```bash
pip install -r requirements.txt
```

Keep `main.py` and `student_performance.csv` in the same folder, then run:

```bash
python main.py
```

The program creates a `reports` folder with cleaned data, charts, API data (if internet is available), and a text report.

## REST API
The project uses the public JSONPlaceholder endpoint:
https://jsonplaceholder.typicode.com/posts

## Google Colab
Open `Python_Data_Analysis.ipynb` in Google Colab and run all cells from top to bottom.

## Author
Python Programming Intern
