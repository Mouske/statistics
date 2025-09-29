# 📊 Day 1 – Unit 1: Theory  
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
- Mean = 4  
- Deviations = [-2, 0, 2]  
- Squared = [4, 0, 4]  
- Variance = (4+0+4)/3 = 2.67  

#### Sample Variance ($s^2$)  
When you only have a **sample of the population**, we divide by $(n-1)$ instead of $n$.  
This is called **Bessel’s correction**.  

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



## 4. Outliers and Missing Data  

### 4.1 Outliers  
- **Z-score method:**  
  $$
  z = \frac{x - \bar{x}}{s}
  $$  
  If $|z| > 3$ → potential outlier.  

- **IQR method:**  
  - Outlier if $x < Q1 - 1.5 \times IQR$ or $x > Q3 + 1.5 \times IQR$  

### 4.2 Missing Data  
- **Types:**  
  - MCAR (Missing Completely at Random).  
  - MAR (Missing at Random).  
  - MNAR (Missing Not at Random).  

- **Strategies:**  
  - Drop missing values (simple, risky).  
  - Impute with mean/median/mode.  
  - **Advanced approaches:** machine learning imputation (e.g., k-NN, regression, or tree-based models).  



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


