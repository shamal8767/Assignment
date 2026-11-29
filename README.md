# Employee Workforce Segmentation

## Project Overview

Employee Workforce Segmentation is an unsupervised machine learning project that identifies groups of employees based on similar workforce characteristics.

The project uses the IBM HR Analytics Employee Attrition dataset and applies K-Means Clustering, Hierarchical Clustering and Principal Component Analysis (PCA).

An interactive Streamlit dashboard is developed to visualise the segmentation results.

## Project Objectives

- Perform exploratory data analysis.
- Clean and preprocess employee data.
- Apply numerical scaling and categorical encoding.
- Implement K-Means Clustering.
- Implement Hierarchical Clustering.
- Select cluster count using Elbow Method and Silhouette Score.
- Apply PCA for dimensionality reduction.
- Analyse workforce segments, performance and attrition patterns.
- Develop an interactive workforce analytics dashboard.

## Dataset

**Dataset:** IBM HR Analytics Employee Attrition

- Records: 1,470
- Columns: 35
- Missing values: 0
- Duplicate records: 0

Place the CSV file in:

`data/HR-Employee-Attrition.csv`

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- SciPy
- Plotly
- Streamlit
- Jupyter Notebook

## Machine Learning Techniques

### 1. K-Means Clustering

K-Means groups employees based on similarity in their processed workforce features.

Four clusters were selected for the main interpretation.

K-Means silhouette score at K = 4: **0.0795**.

### 2. Hierarchical Clustering

Agglomerative Hierarchical Clustering was implemented using Ward linkage.

Four clusters were generated for comparison.

Hierarchical silhouette score: **0.0687**.

### 3. Principal Component Analysis

PCA was used to reduce dimensionality and visualise the employee segments.

- Original processed features: 51
- Components for 80% variance: 17
- Components for 90% variance: 23
- First two components explain: 24.27%

## Key Workforce Findings

| Cluster | Employees | Attrition Percentage |
|---|---:|---:|
| 0 | 720 | 20.83% |
| 1 | 335 | 9.55% |
| 2 | 197 | 18.78% |
| 3 | 218 | 8.26% |

Cluster 0 has the highest observed attrition percentage, while Cluster 3 has the lowest.

Cluster 2 contains employees with PerformanceRating = 4 exclusively, but still has a relatively high attrition percentage.

## Project Structure

```text
Assignment4_Employee_Workforce_Segmentation/
│
├── dashboard/
│   ├── app.py
│   ├── employee_segmentation_data.csv
│   └── pca_clusters.png
│
├── data/
│   └── HR-Employee-Attrition.csv
│
├── notebooks/
│   └── Employee_Workforce_Segmentation.ipynb
│
├── reports/
│   ├── Employee_Segmentation_Report.docx
│   ├── PCA_Summary.md
│   └── PCA_Summary.csv
│
└── README.md
```

## Installation

Install the required packages:

```bash
python -m pip install pandas numpy matplotlib seaborn scikit-learn scipy jupyter notebook streamlit plotly
```

## Run the Jupyter Notebook

Open:

`notebooks/Employee_Workforce_Segmentation.ipynb`

Run the notebook cells in sequence.

## Run the Streamlit Dashboard

From the project root directory:

```bash
python -m streamlit run dashboard/app.py
```

The dashboard provides:

- Employee count and attrition metrics.
- Cluster distribution.
- Attrition analysis.
- Department distribution.
- Performance rating analysis.
- PCA visualisation.
- Filterable employee records.
- CSV download.

## Reports and Deliverables

1. Employee Segmentation Report.
2. PCA Summary.
3. Workforce Analytics Dashboard.
4. Jupyter Notebook containing the complete implementation.

## Limitations

The silhouette scores are relatively low, indicating overlapping clusters. Four clusters were selected for interpretability, although K = 2 had the highest silhouette score.

The overall Attrition = Yes percentage is a dataset proportion, not an annual attrition rate. Cluster attrition percentages are descriptive and do not establish causation or predict individual employee behaviour.

## Conclusion

This project demonstrates the application of unsupervised machine learning techniques to employee workforce segmentation. K-Means, Hierarchical Clustering and PCA provide different ways to explore employee similarities and workforce structure.

The interactive dashboard makes the results easier to explore and interpret for workforce planning.
