# Methodology: Choosing Between Parametric and Non-Parametric Tests

Statistical tests can be broadly divided into **parametric** (assume specific distributional properties) and **non-parametric** (distribution-free, often rank-based).  
Choosing the right one depends on your **data type**, **distribution**, and **assumptions**.  

## Step 1: Identify Data Type

1. **Categorical (nominal/ordinal)**  
   - Use **non-parametric tests** (Chi-square, Fisher’s Exact, Mann-Whitney, etc.).  

2. **Continuous (interval/ratio)**  
   - Continue to Step 2 (check assumptions).  


## Step 2: Check Sample Size

- **Large sample size (n > 30 per group):**  
  Parametric tests are often robust due to the **Central Limit Theorem**, even with mild deviations from normality.  

- **Small sample size (n ≤ 30):**  
  Assumptions matter more — if not met, use non-parametric.  


## Step 3: Test Normality of Data

### Statistical Tests
- **Shapiro–Wilk Test** (recommended for small samples).  
  - *H0: Data are normally distributed*.  
  - If **p < 0.05** → reject H0 → not normal.  

- **Kolmogorov–Smirnov Test** (sensitive for larger samples).  
  - *H0: Sample distribution = reference distribution*.  

### Graphical Checks
- **Histogram** → look for skewness, kurtosis, outliers.  
- **Q–Q Plot** → points should lie on diagonal if normal.  

```python
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

data = np.random.exponential(scale=2, size=50)  # skewed data

# Shapiro-Wilk
stat, p = stats.shapiro(data)
print("Shapiro-Wilk:", stat, "p-value:", p)

# Plots
plt.hist(data, bins=15, edgecolor='black')
plt.title("Histogram")
plt.show()

stats.probplot(data, dist="norm", plot=plt)
plt.show()
```

### Not normal
![alt text](assets/not-normal-histogram.png)
![alt text](assets/not-normal-qqplot.png)

### Vs normal
![alt text](assets/normal-histogram.png)
![alt text](assets/normal-qqplot.png)

## Step 4: Check Homogeneity of Variance (if comparing groups)

* **Levene’s Test** or **Bartlett’s Test**

  * *H0: Variances are equal*.
  * If **p < 0.05** → variances not equal → parametric assumptions violated.


## Step 5: Decision Rules

| Condition                               | Suggested Approach        |
| --------------------------------------- | ------------------------- |
| Data categorical (nominal/ordinal)      | Non-parametric            |
| Continuous + normal + equal variances   | Parametric                |
| Continuous + normal + unequal variances | Parametric (Welch’s test) |
| Continuous + not normal + large n       | Parametric may still work |
| Continuous + not normal + small n       | Non-parametric            |
| Presence of strong outliers             | Non-parametric preferred  |


## Step 6: Choose the Appropriate Test

| Goal                           | Parametric Test         | Non-Parametric Test         |
| ------------------------------ | ----------------------- | --------------------------- |
| Compare 2 independent groups   | Independent *t*-test    | Mann–Whitney U              |
| Compare 2 related groups       | Paired *t*-test         | Wilcoxon Signed-Rank        |
| Compare >2 independent groups  | One-way ANOVA           | Kruskal–Wallis H            |
| Compare >2 related groups      | Repeated-measures ANOVA | Friedman Test               |
| Association (categorical vars) | —                       | Chi-square / Fisher’s Exact |

![alt text](assets/stattesttree.png)

Source:
https://www.statology.org/choosing-the-right-statistical-test-a-decision-tree-approach/


# Key Takeaways

* Always **check assumptions first** (normality + variance homogeneity).
* **Parametric tests** are more powerful but require assumptions.
* **Non-parametric tests** are more robust for small, skewed, ordinal, or outlier-heavy data.
* For large samples, parametric tests are often valid even with mild non-normality.

