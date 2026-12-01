
# Python and Data Wrangling

## Project Overview
This project focuses on data exploration, cleaning, preprocessing, transformation, and exploratory data analysis using Python.

The project uses a workout dataset containing information about workout duration, pulse, maximum pulse, dates, and calories burned.

## Objectives
- Explore and understand the dataset.
- Identify and handle missing values and duplicate records.
- Clean and preprocess raw data.
- Perform feature engineering and data transformation.
- Apply filtering, sorting, grouping, and merging.
- Perform numerical analysis using NumPy.
- Visualize data using Matplotlib and Seaborn.
- Export the cleaned and processed dataset.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- VS Code

## Project Structure
```text
Python-Data-Wrangling/
├── data/
│   ├── raw/
│   │   └── data.csv
│   └── cleaned/
│       ├── cleaned_data.csv
│       └── final_analysis_dataset.csv
├── notebooks/
│   └── data_cleaning.ipynb
├── visualizations/
├── src/
│   └── data_cleaning.py
├── requirements.txt
└── README.md
```

## Data Cleaning and Processing
- Converted date values into datetime format.
- Removed duplicate records.
- Handled missing calorie values using median imputation.
- Created a Pulse_Difference feature.
- Categorized workout duration into Short, Moderate, and Long.
- Merged additional category descriptions.

## Exploratory Data Analysis
- Analyzed workout duration and calorie distributions.
- Examined the relationship between duration and calories.
- Compared average pulse and calories across workout categories.
- Investigated potential outliers using the IQR method.

## Visualizations
The project includes:
- Duration distribution histogram.
- Calories distribution histogram.
- Duration vs Calories scatter plot.

## How to Run

1. Clone the repository.
2. Navigate to the project directory.
3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Python script:

```bash
python src/data_cleaning.py
```

5. Open the Jupyter Notebook:

```bash
jupyter notebook
```

## Key Learning Outcomes
- Practical experience with Pandas and NumPy.
- Data cleaning and preprocessing techniques.
- Feature engineering and data transformation.
- Exploratory data analysis.
- Data visualization.
- Building reusable Python scripts.

## Author
Akansha Mukherjee
