# 📊 Unit 1: Theory  
## Foundations of Statistics & Data Exploration  



## 🎯 Learning Objectives
By the end of this unit, you should be able to:  
- Distinguish between **types of data** (categorical, ordinal, numerical).  
- Compute and interpret **descriptive statistics** step by step.  
- Understand differences between **sample and population variance**.  
- Explain how **outliers** and **missing values** affect analysis.  
- Use **visualizations** for both univariate and multivariate data.  



## 1. Why Statistics Matters
Statistics is the language of data.  
As a data analyst or data scientist, you will use it to:  
- Summarize data into **meaningful insights**.  
- Detect **patterns, trends, and anomalies**.  
- Make **decisions under uncertainty**.  
- Communicate results clearly in interviews and business contexts.  



## 2. Types of Data
### 2.1 Categorical (Qualitative) Data
- Labels or names, no inherent numeric meaning.  
- Examples: gender (male/female), country (USA, France).  
- Visuals: bar charts, pie charts.  

### 2.2 Ordinal Data
- Categories with an inherent order, but distances are not meaningful.  
- Examples: satisfaction rating (low, medium, high).  
- Visuals: ordered bar charts.  

### 2.3 Numerical (Quantitative) Data
- Expressed as numbers. Arithmetic operations make sense.  

**Two common ways to classify numerical data:**  

1. **Discrete vs. Continuous**  
   - **Discrete**: countable values (e.g., number of purchases).  
   - **Continuous**: measurable values (e.g., height, income).  

2. **Interval vs. Ratio** (measurement scales)  
   - **Interval scale**: meaningful differences, but no true zero.  
     Example: temperature in Celsius (20°C is 10° more than 10°C, but 0°C does not mean "no temperature").  
   - **Ratio scale**: meaningful differences **and** a true zero.  
     Example: income, weight, distance (0 means none).  

💡 Depending on the curriculum depth, you may use either classification or both.  



## 3. Descriptive Statistics  

### 3.1 Measures of Central Tendency  

**Mean (Average)**  
$$
\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n}
$$  

- Example: values = [10, 20, 30]  
  $$
  \bar{x} = \frac{10+20+30}{3} = 20
  $$  

**Median (Middle Value)**  
- Arrange values in ascending order.  
- If $n$ is odd → middle value.  
- If $n$ is even → average of two middle values.  
- Example: [2, 5, 7, 10] → median = (5+7)/2 = 6  
- **Robust to outliers** (unlike the mean).  

**Mode (Most Frequent Value)**  
- Value that appears most often.  
- Example: [1, 2, 2, 3, 4] → mode = 2  
- Can be **absent** (no repeated values) or **multimodal** (multiple modes).  



### 3.2 Measures of Spread  

**Range**  
$$
\text{Range} = \text{Max} - \text{Min}
$$  
- Example: [5, 8, 12, 20] → Range = 20 - 5 = 15  



### 3.3 Variance and Standard Deviation  

Variance measures how far each value in the dataset is from the mean.  

#### Population Variance ($\sigma^2$)  
When you have data for the **entire population**:  
$$
\sigma^2 = \frac{\sum_{i=1}^{N} (x_i - \mu)^2}{N}
$$  

👉 Example: values = [2, 4, 6] (population)  
- Mean ($\mu$) = 4  
- Deviations = [-2, 0, 2]  
- Squared = [4, 0, 4]  
- Variance = (4+0+4)/3 = 2.67  

#### Sample Variance ($s^2$)  
When you only have a **sample of the population**, we divide by $(n-1)$ instead of $n$.  
This is called **Bessel’s correction**.  
When we only have a **sample**, the sample mean $\bar{x}$ is already "pulled" toward the data we observed, making the variance estimate a bit too **small** on average.  
Dividing by $(n-1)$ instead of $n$ corrects this bias and makes $s^2$ an **unbiased estimator** of the true population variance $\sigma^2$.  

👉 In short: use **$n$** if you know the entire population, use **$n-1$** if you only have a sample.


$$
s^2 = \frac{\sum_{i=1}^{n} (x_i - \bar{x})^2}{n - 1}
$$  

👉 Example: same values [2, 4, 6] as a sample  
- Mean = 4  
- Squared deviations = [4, 0, 4]  
- Variance = (4+0+4)/(3-1) = 4  

#### Standard Deviation  
The **square root** of variance:  
$$
\sigma = \sqrt{\sigma^2}, \quad s = \sqrt{s^2}
$$  

### What Variance Really Means

Variance measures **how spread out the data are around the mean**.  

- A **small variance** → data points are close to the mean (low spread, more consistency).  
- A **large variance** → data points are far from the mean (high spread, more variability).  

Because deviations are **squared**, variance emphasizes **larger differences** more strongly.  

👉 Intuition: variance tells you "on average, how far (squared) your data points are from the center."  
For easier interpretation in the same units as the data, we often use the **standard deviation** ($\sqrt{\text{variance}}$).  


### 3.4 When to Use Population vs. Sample Variance  
- **Population variance ($\sigma^2$):**  
  - Use when you have **all possible data points**.  
  - Example: analyzing exam scores of all students in a class.  

- **Sample variance ($s^2$):**  
  - Use when working with a **subset of the population** and you want to generalize.  
  - Example: analyzing exam scores of 30 students sampled from a university with 10,000 students.  

👉 In practice, we almost always compute **sample variance**, since complete populations are rare.  




### 3.5 Interquartile Range (IQR)  
The IQR measures spread of the middle 50% of data.  

$$
\text{IQR} = Q3 - Q1
$$  

- Example: [1, 2, 5, 7, 8, 10, 12]  
  - $Q1 = 2$, $Q3 = 10$ → IQR = 8  

- **Low IQR** → the middle half of the data is tightly packed (low variability).  
- **High IQR** → the middle half of the data is more spread out (higher variability).  

👉 Why useful?  
- It’s **robust to outliers** (since it ignores the extreme 25% on each side).  
- Commonly used to **detect outliers**: a point is often flagged if it lies below $Q1 - 1.5 \times IQR$ or above $Q3 + 1.5 \times IQR$.  

## 4. Outliers and Missing Data  

### 4.1 Outliers  
- **Z-score method:**  
  $$
  z = \frac{x - \bar{x}}{s}
  $$  
  If $|z| > 3$ → potential outlier.  
  A **z-score** tells us **how many standard deviations away a data point is from the mean**
  - $z = 0$ → the value is exactly at the mean.  
  - $z = +1$ → one standard deviation **above** the mean.  
  - $z = -2$ → two standard deviations **below** the mean.  

  👉 **Intuition in real words (IWR):**  
  Z-scores let us **standardize** values, so we can compare them fairly even if they come from different scales.  
  For example:  
  - A math test score of 85 (mean=70, std=10) has $z = 1.5$.  
  - A history test score of 90 (mean=80, std=5) has $z = 2.0$.  

  Even though 85 < 90, the **history score is "better" relative to its group**, because it’s further above its mean.  

- **IQR method:**  
  - Outlier if $x < Q1 - 1.5 \times IQR$ or $x > Q3 + 1.5 \times IQR$  

### 4.2 Missing Data  
- **Types:**  

Missing data can appear in different ways, and the type affects how we handle it.

  1. **MCAR (Missing Completely At Random)**  
    - Missingness is **unrelated to any data**, observed or unobserved.  
    - Example: A survey response is lost due to a printing error.  
    - Implication: Dropping MCAR data usually **doesn’t bias results**.  

  2. **MAR (Missing At Random)**  
    - Missingness is **related to observed data**, but not the missing value itself.  
    - Example: In a survey, younger respondents are less likely to report income. Age is observed, income is missing.  
    - Implication: Can impute missing values using **observed variables** (e.g., regression or mean by age group).  

  3. **MNAR (Missing Not At Random)**  
    - Missingness is **related to the value that is missing** itself.  
    - Example: People with very high incomes choose not to report their income.  
    - Implication: Dropping or simple imputation **can bias results**; advanced techniques (model-based or sensitivity analysis) may be needed.  

💡 **Rule of thumb:**  
- MCAR → safe to drop or impute.  
- MAR → impute using other observed features.  
- MNAR → requires careful modeling or domain knowledge.

## 5. Visualization in Statistics  

- **Univariate visualizations:**  
  - **Histogram**: distribution of numeric data.  
  - **Boxplot**: detect outliers, compare distributions.  
  - **Bar Chart**: compare categories.  

- **Bivariate/Multivariate visualizations:**  
  - **Scatter Plot**: relationship between two variables.  
  - **Heatmaps / Correlation matrices**: explore relationships across multiple variables.  
  - **Pair plots (Seaborn)**: visualize multivariate distributions and correlations.  

💡 Combining univariate + multivariate views = **deeper exploratory analysis**.  



## 📝 Key Takeaways
- Data types determine which methods/visuals to use.  
- Mean is sensitive to outliers; median is robust; mode may be absent or multiple.  
- Population variance ($\sigma^2$) vs. Sample variance ($s^2$): know the difference and when to use.  
- Variance, SD, and IQR capture variability.  
- Outliers and missing values require thoughtful handling.  
- Visualization scales from **univariate** to **multivariate** to unlock insights.  


