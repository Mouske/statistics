# 📊 Mini Project: Climate Change Dataset Analysis

## 🎯 Objective
The goal of this project is to **apply inferential statistics techniques** to a climate change dataset.  
You will practice:

- Sampling and estimation
- Confidence interval computation
- Hypothesis testing (t-tests)
- Interpreting p-values and statistical power

The [dataset](https://www.kaggle.com/datasets/berkeleyearth/climate-change-earth-surface-temperature-data) contains global land and ocean temperature records dating back to 1750, with monthly and yearly averages.



## Dataset
You'll use this file first: GlobalTemperatures.csv

Columns relevant to this project:

- `dt` – Date of observation (YYYY-MM-DD)
- `Year` – Year extracted from the `dt` column
- `LandAverageTemperature` – Average land temperature (°C)
- `LandAverageTemperatureUncertainty` – Uncertainty of the land temperature

**Note:** For this project, we will focus primarily on `LandAverageTemperature` and its trends over time. Aggregation by year will be performed to reduce variability.

Then you will use two other files with finer granularity: by country and by city.


## Project Guidelines

1. **Explore the data**
   - Load the dataset and inspect the first rows.
   - Check data types, missing values, and basic descriptive statistics.
   - Identify numerical vs categorical variables (in this case, mostly numerical except `dt`).

You'll need to use what you've learned so far:

- **Confidence intervals**
- **Hypothesis testing**
   - Use p-values to accept/reject hypotheses and interpret results.
- **Statistical power**
   - Compute power to detect meaningful changes in your dataset.


## 🔹 Questions to Explore
**GlobalTemperatures.csv**
1. Is the **average global land temperature** significantly higher in recent years compared to the mid-19th century? 
2. Can we detect **significant differences between multi-year periods** (e.g., 1845–1855 vs 2010–2020)?
3. How has the **rate of temperature increase** accelerated since 1950?


**GlobalLandTemperaturesByCountry.csv**
1. Seasonal/Monthly patterns. Are certain months showing stronger warming than others?
2. Has the seasonality of temperatures shifted (e.g., warmer winters, hotter summers)?
3. Which countries have warmed the most/least?
4. Are trends consistent across regions (Europe vs Asia vs Africa)?

**GlobalLandTemperaturesByCity.csv**
1. Is the average temperature in your favorite city significantly higher now than 50 or 100 years ago?
2. Are the summer months significantly warmer today compared to before in Paris or Brussels?

## ✅ Deliverables

- Cleaned dataset ready for analysis.
- A clean jupyter-notebook.
- Descriptive statistics table for numerical columns.
- Confidence intervals for key variables.
- Hypothesis test results with p-values and interpretations.
- Trend analysis charts with slope and acceleration since 1950.
- A short report summarizing findings, including conclusions and limitations.

💡 **Tips**
- Document your reasoning in markdown cells.
- Aggregate data by year to reduce noise.
- Ensure assumptions of t-tests (normality, independent samples) are approximately met or discuss limitations.

Optional:
- If you have enough time you can explore the other csv files to get additional insights.  
