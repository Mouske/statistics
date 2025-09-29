# Unit 5 — Applications of Inference (Python Mini-Project)

## Project Theme: Health and Lifestyle Analysis

This mini-project involves statistical analysis of the **“Heart Disease” dataset** from Kaggle ([link](https://www.kaggle.com/datasets/cherngs/heart-disease-cleveland-uci)), which includes patient information such as age, resting blood pressure, cholesterol, maximum heart rate, exercise-induced angina, and presence of heart disease. The goal is to explore relationships between health metrics to inform risk factors for heart disease.

## 1. Exploring Relationships with Correlation
- Select two numerical variables, for example `age` and `cholesterol`, or `resting blood pressure` and `maximum heart rate`.
- Decide whether **Pearson or Spearman correlation** is more appropriate based on the data distribution and scatterplots.
- Compute the correlation coefficient **and test its significance** (report the p-value).
- Interpret the direction, strength, and statistical significance of the relationship in a medical context.

## 2. Correlation Matrix and Heatmap
- Compute a **correlation matrix** of all numerical features.
- Visualize the matrix with a **heatmap**.
- Highlight correlations that are **statistically significant**.
- Discuss whether any correlations match medical expectations (e.g., age vs maximum heart rate).

## 3. Case Study: Heart Disease Risk Factors
- Focus on `target` (presence of heart disease: 0 = no, 1 = yes) as the outcome.
- Identify which numerical variables have the strongest correlation with `target`.
- Comment on whether the relationships are linear or monotonic.
- Discuss the implications of statistically significant correlations for understanding risk factors.

## 4. Limitations and Recommendations
- Summarize findings: Which health metrics are most strongly associated with heart disease?
- Discuss limitations of correlation analysis (correlation ≠ causation, confounding factors, small sample size).
- Suggest how these insights could inform preventative healthcare or patient monitoring.
