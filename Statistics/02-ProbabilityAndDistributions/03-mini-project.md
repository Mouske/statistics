# 📊 Mini-Project — Probability & Distributions

## Project Context

In this mini-project, you will apply the concepts of **probability, random variables, and distributions** to a real-world dataset.  
The goal is to **analyze patterns, quantify uncertainty, and visualize data distributions**, reinforcing the skills learned in Unit 2.

**Dataset Suggestion:** [Adult Income Dataset](https://archive.ics.uci.edu/ml/datasets/adult)  
- Contains demographic and financial information about adults, including age, education, occupation, and income level.  
- Useful for exploring continuous variables (age, hours per week) and categorical variables (education, occupation, income bracket).

## Project Guidelines

- **Explore the dataset:**  
  - Load the CSV into a pandas DataFrame.  
  - Inspect data types, missing values, and basic summary statistics.  

- **Analyze continuous variables:**  
  - Focus on `age` and `hours-per-week`.  
  - Compute mean, median, mode, variance, standard deviation, and IQR.  
  - Plot histograms and boxplots to visualize distributions and detect skewness/outliers.  

- **Investigate relationships and probabilities:**  
  - Calculate probabilities for categorical features, e.g., P(high income | college degree).  
  - Use conditional probabilities to understand how demographics affect income or work hours.  
  - Optionally, create binned groups for age or hours and analyze probabilities of high income per group.  

- **Random Variables & Distribution Exploration:**  
  - Treat continuous features as random variables.  
  - Compute expected value and variance.  
  - Compare observed distributions with theoretical ones (e.g., Normal approximation).  

- **Visualization:**  
  - Histograms, density plots, and boxplots for continuous variables.  
  - Overlay Normal curves where relevant.  
  - Bar charts for categorical probability analysis.  

- **Insights & Interpretation:**  
  - Summarize findings in plain language.  
  - Identify trends, unusual patterns, or relationships between variables.  
  - Reflect on which distributions fit the data best and why.  

💡 **Optional Extensions:**  
- Compare distributions of continuous variables across different income groups.  
- Simulate sampling from distributions and illustrate the Central Limit Theorem.  
- Analyze correlations between numerical variables and interpret.

**Key Takeaway:** By working on a different dataset, you reinforce your understanding of probability, distributions, random variables, and exploratory analysis while gaining practical experience for real-world data scenarios.
