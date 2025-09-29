# 📘 Advanced Inferential Statistics

Inferential statistics allows us to draw conclusions about a population based on sample data.
We will focus on advanced techniques, including categorical analysis (Chi-Square), comparisons of multiple groups (ANOVA), effect sizes, and statistical power.

You will be able to:
- Test relationships between categorical variables.
- Compare means across multiple groups.
- Quantify effect sizes and assess statistical power.

## 1. Chi-Square Test  

### Core Idea  
The **Chi-Square ($\chi^2$) test** is used to analyze **categorical data**.  
It helps us check whether there is a **significant relationship between two categorical variables**, or whether observed data fits an expected distribution.  

There are two common types:  
1. **Chi-Square Test of Independence** → Are two categorical variables related?  
2. **Chi-Square Goodness-of-Fit Test** → Does the observed distribution match an expected distribution?  



### Example: Titanic Survival by Gender  

We want to test whether **survival is independent of gender**.  

**Step 1. Define hypotheses**  
- $H_0$: Survival is independent of gender (no association).  
- $H_1$: Survival is dependent on gender (there is an association).  

This is a **Chi-Square Test of Independence**.  



**Step 2. Construct the contingency table**  

|              | Survived = 0 | Survived = 1 | Total |  
|--------------|--------------|--------------|-------|  
| Male         |     468      |     109      |  577  |  
| Female       |      81      |     233      |  314  |  
| **Total**    |     549      |     342      |  891  |  

This shows observed frequencies.  



**Step 3. Expected frequencies under $H_0$**  
If survival is **independent** of gender, the expected count =  
$$
E_{ij} = \frac{(\text{row total})(\text{column total})}{\text{grand total}}
$$  

Example: Expected males who survived =  
$$
\frac{577 \times 342}{891} \approx 221.  
$$  

But the observed value was **109**, much lower.  



**Step 4. Compute the test statistic**  
The Chi-Square statistic is:  
$$
\chi^2 = \sum \frac{(O_{ij} - E_{ij})^2}{E_{ij}}
$$  
where $O_{ij}$ = observed frequency, $E_{ij}$ = expected frequency.  

For this table, $\chi^2 \approx 260.7$.  



**Step 5. Degrees of Freedom**  
For a contingency table:  
$$
df = (r-1)(c-1)
$$  
where $r =$ number of rows, $c =$ number of columns.  
Here: $df = (2-1)(2-1) = 1$.  



**Step 6. Find the p-value**  
Using the Chi-Square distribution with df = 1:  
- p-value $\ll 0.001$ (very small).  



**Step 7. Decision**  
- Since p < 0.05, we **reject $H_0$**.  
- Conclusion: Survival **depends on gender** — there is a strong association.  



### Errors in Chi-Square Testing  
- **Type I Error:** Conclude a relationship exists when it doesn’t (false positive).  
- **Type II Error:** Fail to detect a relationship that exists (false negative).  



### Interpretation  
- Males had a much lower survival rate than expected under independence.  
- Females had a much higher survival rate.  
- This confirms the historical account: **“Women and children first.”**  



### When to Use Each Test  
- **Chi-Square Test of Independence:** Two categorical variables (e.g., survival vs class, survival vs gender).  
- **Chi-Square Goodness-of-Fit:** One categorical variable, checking whether its distribution matches expected proportions (e.g., equal proportions across classes).  



### Limitations  
- Expected frequencies should generally be ≥ 5 in each cell for validity.  
- Works only with **categorical** variables, not continuous ones.  
- Large samples may detect tiny, non-practically important differences.  



### Takeaway  
The Chi-Square test is one of the most widely used tools in inferential statistics for categorical data. It helps answer:  
- Are variables related (independence)?  
- Do observed frequencies match expected frequencies (goodness-of-fit)?  

## 2. ANOVA (Analysis of Variance)

### Core Idea
ANOVA tests whether the **means of three or more groups** are significantly different.  

- **Null Hypothesis ($H_0$):** All group means are equal  
- **Alternative Hypothesis ($H_1$):** At least one group mean is different  



### Example Dataset: Study Hours vs. Test Scores

Suppose a school tries **three teaching methods** (A, B, C) and measures **test scores**. Here is a small simulated dataset:

| Student | Method | Score |
|---------|--------|-------|
| 1       | A      | 85    |
| 2       | A      | 88    |
| 3       | A      | 90    |
| 4       | B      | 78    |
| 5       | B      | 82    |
| 6       | B      | 80    |
| 7       | C      | 92    |
| 8       | C      | 95    |
| 9       | C      | 94    |

**Step 1. Hypotheses**  
- $H_0$: Mean score A = Mean score B = Mean score C  
- $H_1$: At least one mean is different  



**Step 2. Compute Group Means and Overall Mean**  

- Mean A = (85+88+90)/3 = 87.67  
- Mean B = (78+82+80)/3 = 80.0  
- Mean C = (92+95+94)/3 = 93.67  
- Overall mean = (87.67 + 80 + 93.67)/3 ≈ 87.11  



**Step 3. Between-group and Within-group Variability**  

- **SSB (Between groups):** Sum of squared differences between each group mean and overall mean, weighted by group size  
  - Example:  
    $$
    SSB = 3*(87.67-87.78)^2 + 3*(80-87.78)^2 + 3*(93.67-87.78)^2 \approx 152.89
    $$

- **SSW (Within groups):** Sum of squared differences between individual scores and their group mean  
  - Example:  
    $$
    SSW = (85-87.67)^2 + (88-87.67)^2 + (90-87.67)^2 + ... \approx 38.0
    $$



**Step 4. Compute F-statistic**  

- df_between = k - 1 = 3-1 = 2  
- df_within = N - k = 9-3 = 6  
- MSB = SSB / df_between ≈ 152.89 / 2 ≈ 76.44  
- MSW = SSW / df_within ≈ 38 / 6 ≈ 6.33  
- F = MSB / MSW ≈ 76.44 / 6.33 ≈ 12.07  



**Step 5. Compute p-value and Interpret**  

- Compare F = 12.07 to F-distribution with df_between=2 and df_within=6  
- p-value < 0.01 → reject $H_0$  
- **Conclusion:** At least one teaching method significantly affects test scores  



**Step 6. Post-hoc Analysis**  

- Use Tukey’s HSD or pairwise t-tests to find which groups differ:  
  - Method B vs. C → significant difference  
  - Method A vs. B → moderate difference  
  - Method A vs. C → may not be significant depending on sample size  



### Summary

- **ANOVA** partitions variance to test for differences in means  
- **F-statistic** compares between-group to within-group variability  
- **p-value** determines significance  
- Post-hoc tests identify **specific group differences**  


**Alternative datasets for practice:**  
- Diet type vs. weight loss  
- Fertilizer type vs. plant growth  
- Marketing campaign vs. sales  

## 3. Effect Size and Statistical Power for ANOVA

While p-values tell us **if a difference exists**, **effect size** tells us **how large the difference is**, and **power** tells us **how likely we are to detect it**.


### 3.1 Effect Size for ANOVA

#### 3.1.1 Eta-squared ($\eta^2$)
* Use when:
  * You have ANOVA with more than two groups.
  * You want to measure the proportion of variance explained by the factor.

* Measures **proportion of total variance explained by the factor**.
* Formula:

$$
\eta^2 = \frac{SS_{between}}{SS_{total}}
$$

* $SS_{between}$ = sum of squares between groups
* $SS_{total}$ = total sum of squares

**Interpretation:**

* 0.01 → small effect
* 0.06 → medium effect
* 0.14 → large effect

**Example:** Suppose we conduct a one-way ANOVA for temperatures across 3 cities:

* $SS_{between} = 120$
* $SS_{total} = 300$

Then:

$$
\eta^2 = 120 / 300 = 0.4
$$

* Large effect: 40% of the variability is explained by city differences.

Sure! Let’s extend the previous **ANOVA city temperature example** and compute **eta-squared ($\eta^2$)** to measure the effect size.

##### Example: Eta-Squared for ANOVA

**Scenario:** Compare average monthly temperatures of three cities: City A, City B, City C.

```python
import numpy as np
from scipy.stats import f_oneway

# Sample data
city_a = [23, 22, 24, 25, 23]
city_b = [28, 27, 29, 30, 28]
city_c = [24, 25, 23, 22, 24]

# Perform one-way ANOVA
f_stat, p_value = f_oneway(city_a, city_b, city_c)
print("F-statistic:", f_stat, "p-value:", p_value)

# Compute eta-squared
all_data = np.concatenate([city_a, city_b, city_c])
grand_mean = np.mean(all_data)

# Sum of squares between groups
ss_between = sum(len(g)*(np.mean(g)-grand_mean)**2 for g in [city_a, city_b, city_c])

# Total sum of squares
ss_total = sum((x-grand_mean)**2 for x in all_data)

eta_squared = ss_between / ss_total
print("Eta-squared:", eta_squared)
```

##### Step 1: ANOVA Results

* F-statistic: large → indicates significant differences between cities
* p-value < 0.05 → reject $H_0$: at least one city differs in average temperature

##### Step 2: Eta-Squared Interpretation

* Suppose the computation gives $\eta^2 = 0.62$

**Meaning:**

* 62% of the total variability in temperature is explained by the **city factor**.
* This is a **large effect size**, indicating that **city location strongly affects average temperature**.

##### ✅ Key Takeaways

* **ANOVA tells you if there’s a significant difference**, but doesn’t quantify how strong the effect is.
* **Eta-squared ($\eta^2$)** quantifies the proportion of total variance explained by your factor (here, city).
* Large $\eta^2$ → factor has a strong influence; small $\eta^2$ → weak influence.

#### 3.1.2. Cohen’s f

* Another measure of effect size for ANOVA.
* Use when:
  * You have exactly two groups.
  * You want a standardized mean difference.
* Formula:

$$
f = \sqrt{\frac{\eta^2}{1-\eta^2}}
$$

**Example:** With $\eta^2 = 0.4$:

$$
f = \sqrt{\frac{0.4}{1-0.4}} = \sqrt{\frac{0.4}{0.6}} \approx 0.816
$$

* Large effect (Cohen’s conventions: 0.10 small, 0.25 medium, 0.40 large).



##### Example Scenario: Comparing Average Temperatures Across Cities

**Problem:** You have average monthly temperature data from **three cities**: City A, City B, and City C. You want to know if there is a difference in average temperatures between the cities.


##### Step 1: Why Not Just Use t-tests?

* You might think: “I can just do t-tests between each pair of cities.”

* There are three possible pairs:

  1. City A vs City B
  2. City A vs City C
  3. City B vs City C

* Problem: Performing multiple t-tests **increases the chance of Type I error** (false positives).

  * Example: If α = 0.05, doing 3 tests raises the chance of incorrectly rejecting a true null hypothesis.


##### Step 2: Use One-Way ANOVA

* ANOVA lets you **test all groups at once**:

  * Null hypothesis $H_0$: All group means are equal.
  * Alternative hypothesis $H_1$: At least one group mean differs.
* This controls the **overall Type I error rate**.

**Python Example:**

```python
from scipy.stats import f_oneway

city_a = [23, 22, 24, 25, 23]
city_b = [28, 27, 29, 30, 28]
city_c = [24, 25, 23, 22, 24]

stat, p = f_oneway(city_a, city_b, city_c)
print("F-statistic:", stat, "p-value:", p)
```

* If `p < 0.05`, we **reject $H_0$**: at least one city differs.

##### Step 3: Pairwise Comparisons (Post-hoc)

* ANOVA shows if there is an overall difference among groups, but it doesn’t tell us *where* the difference is.  
* Post-hoc tests like **Tukey’s HSD** identify which groups differ, while measures like **Cohen’s d** describe *how large* those differences are.  
* Tukey’s HSD works by comparing **all possible pairs of group means** and adjusts for multiple comparisons, so the chance of false positives is controlled.  

* After ANOVA, you can **identify which cities differ** using **post-hoc tests** like Tukey’s HSD.  
* Example:

  * Tukey test shows **City A ≈ City C**, but **City B is significantly warmer than both**.  
* Here, **Cohen’s d** can be computed for each pair to quantify effect size.  



#### ✅ Key Takeaways

* **ANOVA:** Use when comparing **three or more groups** simultaneously to avoid inflating Type I error.
* **Pairwise comparisons:** Use after a significant ANOVA to see **which specific groups differ**, and optionally report effect sizes (Cohen’s d).


### 3.2. Statistical Power in ANOVA

**Power (1 - β):** Probability of detecting a true effect.

**Factors affecting power:**

1. **Effect size (f or η²):** Larger differences → higher power.
2. **Sample size (n per group):** More participants → higher power.
3. **Number of groups (k):** More groups → smaller per-group power if sample size fixed.
4. **Significance level (α):** Higher α → higher power but more Type I errors.

**Example:**

* One-way ANOVA: 3 groups, n = 20 per group, medium effect (f = 0.25), α = 0.05.
* Using power analysis formulas or software (e.g., `statsmodels` in Python), power ≈ 0.55 → moderate chance of detecting the effect.

**Python Example (Power Analysis):**

```python
from statsmodels.stats.power import FTestAnovaPower

analysis = FTestAnovaPower()
power = analysis.solve_power(effect_size=0.25, nobs=20*3, alpha=0.05, k_groups=3)
print("Power:", power)
```

**Interpretation:**

* Power < 0.8 → may need larger sample size or larger effect to reliably detect differences.


### ✅ Summary

* **Effect size for ANOVA** quantifies magnitude of differences, beyond p-values.

  * Eta-squared ($\eta^2$) and Cohen’s f are common measures.
* **Power analysis** informs the probability of detecting true effects.

  * Influenced by effect size, sample size, α-level, and number of groups.
* Always report both **statistical significance** and **effect size** for meaningful interpretation.


## 4. Real-Life Applications  

- **Medicine:** Does a new drug improve recovery time compared to placebo? (t-test).  
- **Marketing:** Do users who see an ad have higher conversion rates? (Chi-square test).  
- **Education:** Do students from different schools have significantly different test scores? (ANOVA).  
