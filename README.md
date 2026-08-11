# 📊 AI Data Analyst Agent

An AI-powered data analysis application that helps users analyze datasets using **automated data profiling, cleaning, visualization, natural-language querying, AI-generated insights, trend analysis, and PDF reporting**.

The application is built with Python and Streamlit and uses **Ollama** to interpret natural-language questions and generate data-driven explanations.

---

## 🚀 Features

### 📂 Dataset Management

* Upload CSV and Excel datasets
* Automatic dataset validation
* Dataset preview
* Dataset dimensions and data-quality overview

### 🧹 Data Cleaning

* Missing-value detection
* Missing-value handling
* Duplicate-row removal
* Automatic data-type correction
* Cleaned dataset preview

### 📈 Statistical Analysis

* Numeric summary statistics
* Mean, maximum, minimum and total calculations
* Most common values
* Correlation analysis

### 📊 Interactive Visualization

* Bar charts
* Line charts
* Pie charts
* Histograms
* Box plots
* Scatter plots
* Correlation heatmaps
* Monthly trend analysis

### 🤖 AI Dataset Chat

Users can ask questions about their uploaded dataset in natural language.

Examples:

```text
How many rows are in the dataset?

What is the total sales?

What is the average sales?

Which city has the highest sales?

Which city has the lowest sales?

What are the top 5 cities by sales?

Show me the sales trend over time.
```

The AI converts the question into a structured query, which is then executed using Pandas.

### 📊 AI Chart Generator

Users can describe the visualization they want in natural language.

Example:

```text
Show sales by city
```

The AI determines an appropriate chart type and columns, generates the visualization, and provides a business-oriented explanation.

### 💡 AI Insights & Recommendations

Automatically generates:

* Key dataset findings
* Data-driven observations
* Business recommendations

### 📄 Automated PDF Reports

Generate downloadable PDF reports containing:

* Dataset overview
* Data quality information
* Statistical analysis
* Visualizations
* AI insights
* Business recommendations

---

## 🏗️ Project Architecture

```text
AI-Data-Analyst-Agent/
│
├── app.py
│
├── analysis/
│   ├── profiler.py
│   ├── cleaning.py
│   ├── statistics.py
│   ├── visualization.py
│   ├── query_engine.py
│   ├── query_executor.py
│   └── trends.py
│
├── agents/
│   ├── analyst_agent.py
│   ├── visualization_agent.py
│   └── insight_agent.py
│
├── frontend/
│   └── pages/
│       ├── dashboard.py
│       ├── cleaning.py
│       ├── visualization.py
│       ├── ai_chat.py
│       └── reports.py
│
├── llm/
│   ├── ollama.py
│   └── prompt.py
│
├── reports/
│   └── pdf_generator.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔄 Application Workflow

```text
Upload Dataset
      ↓
Dataset Profiling
      ↓
Data Cleaning
      ↓
Statistical Analysis
      ↓
Visualization
      ↓
Natural Language Query
      ↓
AI Query Interpretation
      ↓
Pandas Query Execution
      ↓
AI Insights & Recommendations
      ↓
PDF Report
```

---

## 🧠 AI Query Architecture

The AI Chat system uses a structured approach rather than allowing the LLM to directly manipulate the dataset.

```text
User Question
      ↓
Ollama
      ↓
Structured JSON Query
      ↓
Query Validation
      ↓
Pandas Query Engine
      ↓
Result
      ↓
Streamlit Response
```

Supported operations include:

* `total`
* `average`
* `maximum`
* `minimum`
* `count`
* `top_categories`
* `bottom_categories`
* `highest_category`
* `lowest_category`
* `trend`

This approach helps keep the actual data calculations deterministic and reproducible.

---

## 🛠️ Tech Stack

### Programming & Data Analysis

* Python
* Pandas
* NumPy

### Application

* Streamlit

### Visualization

* Plotly
* Matplotlib

### AI / LLM

* Ollama
* Local Large Language Models

### Reporting

* ReportLab

### Data Processing

* CSV
* Excel
* Pandas DataFrames

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd AI-Data-Analyst-Agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Make sure Ollama is installed and running

The application uses Ollama for natural-language analysis and AI-generated explanations.

Make sure the required local model is available in your Ollama installation.

### 6. Run the application

```bash
streamlit run app.py
```

---

## 📌 Example Use Case

A user uploads a sales dataset containing columns such as:

```text
Date
City
Product
Sales
Quantity
```

The application can then:

1. Detect missing values and duplicates.
2. Clean the dataset.
3. Calculate statistics.
4. Visualize sales by city.
5. Answer:

```text
Which city has the highest sales?
```

6. Analyze monthly sales trends.
7. Generate business recommendations.
8. Create a downloadable PDF report.

---

## 🔒 Data & AI Design

The application separates **AI reasoning from numerical computation**.

The LLM is primarily responsible for interpreting natural-language requests, while Pandas performs the actual calculations.

This architecture reduces the risk of the AI inventing numerical results and makes analytical operations more reproducible.

---

## 📈 Future Improvements

Potential future improvements include:

* More advanced natural-language queries
* Automatic anomaly detection
* Automatic chart selection improvements
* More advanced business KPI detection
* Additional statistical tests
* Multi-dataset analysis
* Authentication and user accounts
* Deployment to a cloud platform
* Automated test coverage
* Improved AI explanations

---

## 👩‍💻 Project

**AI Data Analyst Agent**

A portfolio project demonstrating practical integration of:

**Python + Pandas + Streamlit + Data Analysis + Visualization + LLMs + AI Agents + Automated Reporting**