# DataPilot 📊

## Project Overview

DataPilot is a Python-based data analysis application developed to simplify the process of working with different datasets.

In many data analysis projects, a significant amount of time goes into understanding the dataset, identifying missing values, handling duplicates, performing exploratory data analysis, and creating meaningful visualizations.

DataPilot brings these tasks together in a single application.

Users can upload their own CSV or Excel datasets, and the application automatically examines the data, identifies quality issues, recommends suitable cleaning techniques, performs exploratory data analysis, and generates interactive visualizations.

One of the main ideas behind this project is to make the initial stages of data analysis easier and more accessible. Instead of manually performing every operation, users can explore their datasets through a simple interface and obtain useful insights.

---

## 🎯 Project Objectives

The main objectives of DataPilot are:

- Simplify the process of understanding newly uploaded datasets.
- Automate basic data profiling and data-quality analysis.
- Identify missing values and duplicate records.
- Recommend suitable missing-value handling techniques.
- Allow users to review and approve cleaning operations.
- Perform exploratory data analysis automatically.
- Generate interactive visualizations and dashboards.
- Identify patterns, distributions, correlations, and potential outliers.
- Generate understandable statistical insights.
- Allow users to download cleaned datasets and analysis reports.

---

## ✨ Features

### 1. Dataset Upload

DataPilot supports multiple dataset formats.

- CSV file upload.
- Excel file upload (`.xlsx` and `.xls`).
- Automatic dataset loading.
- Dataset preview.
- Basic dataset information.

### 2. Automated Data Profiling

The application examines the uploaded dataset and provides information about its structure and quality.

Features include:

- Total number of rows and columns.
- Numerical and categorical column identification.
- Data type detection.
- Missing-value identification.
- Missing-value percentage calculation.
- Duplicate record detection.
- Statistical summary generation.
- Basic data-quality scoring.

### 3. Data Cleaning Recommendations

DataPilot identifies missing values and recommends suitable techniques based on the column's data type and numerical distribution.

Available cleaning methods include:

- Mean imputation.
- Median imputation.
- Mode imputation.
- Removing rows containing missing values.
- Duplicate record removal.

Users can review the recommended cleaning method for each column and approve the cleaning process.

The original uploaded dataset is preserved, while cleaning operations are performed on a separate copy.

### 4. Exploratory Data Analysis (EDA)

DataPilot performs exploratory analysis to understand the dataset and identify useful patterns.

EDA includes:

- Descriptive statistical analysis.
- Numerical feature analysis.
- Categorical feature analysis.
- Frequency distribution analysis.
- Correlation analysis.
- Outlier detection using the Interquartile Range (IQR) method.

### 5. Interactive Dashboard

The application generates interactive visualizations using Plotly.

Dashboard components include:

- Numerical distribution histograms.
- Box plots for outlier exploration.
- Categorical distribution bar charts.
- Correlation heatmaps.
- Interactive charts for exploring dataset features.

### 6. Automated Data Insights

DataPilot generates statistical observations from the uploaded dataset.

Some examples include:

- Dataset size and structure.
- Missing-value information.
- Duplicate record information.
- Average, minimum, and maximum numerical values.
- Distribution skewness.
- Frequently occurring categorical values.
- Strong correlations between numerical columns.

These observations help users understand their data without manually calculating every statistic.

### 7. Dataset Question Answering

Users can enter basic questions about their uploaded datasets.

Example questions:

- What is the average sales value?
- Which column contains missing values?
- How many duplicate records are present?
- What is the maximum value of a numerical column?
- Which category appears most frequently?
- What is the minimum value of a particular column?

The application processes supported questions and displays the corresponding results.

### 8. Downloadable Reports

Users can download their analysis results in different formats.

Available downloads include:

- Original dataset in CSV format.
- Analyzed dataset in CSV format.
- Analyzed dataset in Excel format.
- Statistical analysis report in TXT format.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application development |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Plotly | Interactive data visualization |
| Matplotlib | Data visualization support |
| Seaborn | Statistical visualization support |
| Scikit-learn | Machine learning utilities |
| OpenPyXL | Excel file handling |

---

## 📂 Project Structure

```text
DataPilot/
│
├── app.py
│
├── data_loader.py
├── data_profiler.py
├── data_cleaner.py
├── eda_agent.py
├── dashboard.py
├── insight_agent.py
├── report_generator.py
│
├── requirements.txt
├── README.md
├── .gitignore
│
├── uploads/
│
└── outputs/
```

### Module Description

| File | Description |
|---|---|
| `app.py` | Main application that connects all the modules. |
| `data_loader.py` | Handles CSV and Excel dataset uploads. |
| `data_profiler.py` | Analyzes dataset structure, missing values and data quality. |
| `data_cleaner.py` | Recommends and performs approved data-cleaning operations. |
| `eda_agent.py` | Performs exploratory data analysis and outlier detection. |
| `dashboard.py` | Generates interactive charts and visualizations. |
| `insight_agent.py` | Generates statistical insights and answers basic dataset questions. |
| `report_generator.py` | Generates downloadable datasets and analysis reports. |
| `requirements.txt` | Contains the Python libraries required for the project. |

---

## ⚙️ Installation and Setup

Follow these steps to run DataPilot on your local machine.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Directory

```bash
cd DataPilot
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

Once the application starts, open the local URL displayed in your terminal to access DataPilot.

---

## 🔄 Application Workflow

The application follows a simple data analysis workflow:

1. Upload a CSV or Excel dataset.
2. Preview the uploaded data.
3. Examine the dataset structure and data types.
4. Identify missing values and duplicate records.
5. Review the recommended data-cleaning methods.
6. Approve and apply the selected cleaning operations.
7. Perform exploratory data analysis.
8. Explore interactive dashboards and visualizations.
9. Review automatically generated statistical insights.
10. Ask questions about the uploaded dataset.
11. Download the analyzed dataset and reports.

---

## 💡 Why DataPilot?

Every dataset comes with its own structure, characteristics, and data-quality challenges.

Understanding these characteristics before starting an analysis is important.

DataPilot was developed with the idea of reducing repetitive manual work by combining data profiling, cleaning recommendations, exploratory analysis, visualization, and reporting in one application.

Another important aspect is user control. Rather than automatically modifying the original dataset, DataPilot allows users to review the suggested cleaning methods before applying them.

This makes the application useful as a starting point for data exploration and analysis.

---

## 🚀 Future Enhancements

There are several improvements planned for future versions of DataPilot.

- Integration with an actual LLM-powered data analyst.
- Advanced AI agent workflows.
- Natural-language dataset querying.
- Automatic chart recommendations.
- Advanced missing-value imputation techniques.
- Improved outlier detection methods.
- Automatic date and inconsistent data-type correction.
- Advanced dashboard customization.
- PDF and HTML report generation.
- Support for larger datasets.
- Cloud deployment.
- User authentication and dataset management.

---

## 📚 Learning Outcomes

Developing DataPilot provides practical experience in:

- Python programming.
- Data preprocessing and cleaning.
- Exploratory Data Analysis.
- Statistical analysis.
- Data visualization.
- Working with CSV and Excel datasets.
- Streamlit application development.
- Modular Python programming.
- Interactive dashboard development.
- Automating data analysis workflows.

---

## 👨‍💻 Author

**Tirunam Karthik**

Aspiring AI/ML Engineer | Data Science Enthusiast

Interested in building practical applications using Python, Data Science, Machine Learning, and Artificial Intelligence.

---

## ⭐ Acknowledgement

DataPilot is a project developed as part of my learning journey in Python, Data Science, and AI/ML.

While building this application, I focused on understanding how different stages of data analysis can be brought together into one simple and interactive platform.

This project is an ongoing effort, and I look forward to improving it with more advanced automation and AI capabilities.

If you find this project interesting, feel free to explore the repository and share your feedback.

**Thank you for visiting DataPilot!** 🚀