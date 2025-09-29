# Limits of Parametric and Non-Parametric Tests

## 1. Parametric Tests
Parametric tests assume the data follow a specific distribution (usually **normal**) and rely on population parameters such as mean and variance.

**Common Examples:**
- **t-test** (one-sample, independent, paired)  
- **ANOVA**  
- **Pearson correlation**  
- **Linear regression**  

**Limits:**
1. **Assumption of Normality:**  
   Data must be approximately normally distributed.  
   *Example:* Using a t-test on heavily skewed income data may give misleading results.
2. **Homogeneity of Variances:**  
   Groups compared must have similar variances (e.g., ANOVA assumes equal variances).  
   *Example:* One-way ANOVA may be invalid if one group’s variance is much larger than the others.
3. **Sensitivity to Outliers:**  
   Extreme values can distort means and inflate type I error.  
   *Example:* Pearson correlation can be heavily affected by a single extreme point.
4. **Requires Interval or Ratio Scale:**  
   Cannot be applied to ordinal or categorical data.  
   *Example:* Using a t-test on Likert-scale survey data (1–5) is questionable.

**When it works best:**  
Large sample sizes, roughly normal data, continuous measurements, and similar variances.



## 2. Non-Parametric Tests
Non-parametric tests do **not assume a specific distribution**. They often use ranks or medians instead of means.

**Common Examples:**
- **Mann–Whitney U test** (alternative to independent t-test)  
- **Wilcoxon signed-rank test** (alternative to paired t-test)  
- **Kruskal–Wallis test** (alternative to one-way ANOVA)  
- **Spearman correlation** (alternative to Pearson correlation)  
- **Chi-square test of independence** (for categorical data)  

**Limits:**
1. **Lower Power:**  
   Usually less sensitive than parametric tests if parametric assumptions are met.  
   *Example:* Mann–Whitney U may fail to detect a difference that a t-test would find if the data are normal.
2. **Cannot Estimate Parameters:**  
   They do not provide estimates of means or standard deviations, only medians or ranks.  
   *Example:* Wilcoxon test can tell you one group tends to be larger, but not the exact difference in means.
3. **Difficult for Complex Designs:**  
   Non-parametric tests are limited for multi-factor experiments or interactions.  
   *Example:* Non-parametric equivalent of two-way ANOVA is not straightforward.
4. **Tied Values Issue:**  
   Many tied ranks can reduce accuracy.  
   *Example:* In survey data with few possible responses (1–5), Mann–Whitney ranks may have ties, reducing sensitivity.
5. **Chi-square Specific Limitations:**  
   - Requires sufficiently large expected frequencies in each cell (rule of thumb: ≥5).  
   - Cannot measure strength or direction of association, only independence.  
   *Example:* In a 2x2 table with very low counts, chi-square may give inaccurate results; Fisher’s exact test is better.

**When it works best:**  
Small sample sizes, skewed data, ordinal measurements, or when parametric assumptions are violated.



## Summary Table

| Feature                     | Parametric                    | Non-Parametric                   |
|-------------------------------|-------------------------------|---------------------------------|
| Assumptions                  | Normality, equal variances    | Few/no distribution assumptions |
| Data Type                    | Interval/ratio                | Ordinal, interval, or non-normal |
| Sensitivity                  | High (if assumptions met)    | Lower (less sensitive)          |
| Outliers                     | Sensitive                     | More robust                     |
| Provides Parameter Estimates | Yes (mean, SD, effect size) | No (ranks/medians only)         |
| Examples                     | t-test, ANOVA, Pearson       | Mann–Whitney, Wilcoxon, Kruskal–Wallis, Spearman, Chi-square |



## Notes on Chi-Square Test
- Used for **categorical variables** to test independence or goodness-of-fit.  
- Limitations:
  - Requires sufficiently large expected counts.
  - Cannot measure effect size (use Cramér's V or Phi for association strength).  
  - Sensitive to small sample sizes.
