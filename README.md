# Cognifyz Data Science Internship Project

## Project Title
Restaurant Data Analysis and Rating Prediction

## Objective
This project analyzes restaurant data and builds a machine learning model to predict the **Aggregate rating** of a restaurant. It covers all major tasks from the Cognifyz Data Science internship assignment: preprocessing, descriptive analysis, geospatial analysis, table booking and delivery analysis, price range analysis, feature engineering, predictive modeling, customer preference analysis, and data visualization.

## Dataset
- Rows: 9551
- Columns: 26
- Target variable: `Aggregate rating`

## Main Results
- Missing values found only in `Cuisines`: 9
- Most common price range: 1
- Table booking available: 12.12%
- Online delivery available: 25.66%
- Best model: Random Forest

## Folder Structure
```
cognifyz_restaurant_ds_project/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   ├── restaurant_dataset.csv
│   ├── processed_restaurant_dataset.csv
│   ├── numerical_statistics.csv
│   ├── model_results.csv
│   └── analysis_summary.json
├── notebooks/
│   └── restaurant_data_science_project.ipynb
├── src/
│   └── analysis.py
├── charts/
└── reports/
    └── Cognifyz_Data_Science_Project_Report.docx
```

## How to Run
```bash
pip install -r requirements.txt
python src/analysis.py
streamlit run app.py
```

## Model Performance
| Model             |    MAE |   RMSE |     R2 |
|:------------------|-------:|-------:|-------:|
| Random Forest     | 0.1914 | 0.2918 | 0.9626 |
| Decision Tree     | 0.2178 | 0.3343 | 0.9509 |
| Linear Regression | 0.9744 | 1.1936 | 0.3741 |

## LinkedIn Post Hashtags
#cognifyz #cognifyzTech #cognifyzTechnologies #DataScience #MachineLearning #Python #DataAnalytics
