# 📘 Non-Parametric Tests in Inferential Statistics


Non-parametric tests are statistical methods that **do not assume a specific probability distribution** (such as the normal distribution).  
They are especially useful when data violate the assumptions required for parametric tests. 

Instead of analyzing raw values directly, most non-parametric tests work on **ranks** or **counts**, making them more robust but sometimes less powerful than parametric alternatives.  
 

## 1. Comparing Groups

### 1.1. Mann-Whitney U Test (Two Independent Samples)

**Purpose:** Compare whether two independent groups differ in their central tendency without assuming normality.

**Example Scenario:** Compare average temperatures between two cities (City A vs City B) where temperature data is skewed.

#### Steps:

1. Combine all observations from both groups and rank them from smallest to largest.
2. Sum the ranks for each group ($R_1, R_2$).
3. Compute the U-statistic for each group:

$$
U_1 = n_1 n_2 + \frac{n_1(n_1+1)}{2} - R_1
$$

$$
U_2 = n_1 n_2 + \frac{n_2(n_2+1)}{2} - R_2
$$

* $n_1, n_2$ = sample sizes of groups
* $R_1, R_2$ = sum of ranks

4. The smaller $U$ is used to determine significance via a **p-value**.

**Interpretation:**

* Small p-value → reject null hypothesis that the two groups have the same distribution.

**Python Example:**

```python
from scipy.stats import mannwhitneyu

group_a = [23, 21, 25, 22, 24]
group_b = [30, 29, 28, 32, 31]

stat, p = mannwhitneyu(group_a, group_b)
print("U-statistic:", stat, "p-value:", p)
```

### 1.2. Wilcoxon Signed-Rank Test (Paired Samples)

**Purpose:** Compare two **related samples** (paired data) when differences are not normally distributed.

**Example Scenario:** Measure average temperature before and after installing green roofs in the same city over several months.

#### Steps:

1. Compute differences between pairs: $d_i = X_i - Y_i$
2. Rank the absolute differences (ignoring zero differences).
3. Assign signs to ranks according to direction of difference.
4. Compute test statistic $W$ = sum of signed ranks.
5. Compare to critical values or compute p-value.

**Python Example:**

```python
from scipy.stats import wilcoxon

before = [22, 23, 21, 24, 25]
after = [25, 26, 24, 27, 28]

stat, p = wilcoxon(before, after)
print("Wilcoxon statistic:", stat, "p-value:", p)
```

**Interpretation:**

* Small p-value → significant change between paired observations.

### 1.3. Kruskal-Wallis H Test (More than Two Groups)

**Purpose:** Non-parametric alternative to **one-way ANOVA**. Compares **median ranks across multiple groups**.

**Example Scenario:** Compare average monthly temperatures across three cities (A, B, C) where distributions are skewed.

#### Steps:

1. Combine all observations and rank them.
2. Compute sum of ranks for each group ($R_i$).
3. Compute H-statistic:

$$
H = \frac{12}{N(N+1)} \sum_{i=1}^{k} \frac{R_i^2}{n_i} - 3(N+1)
$$

* $N$ = total number of observations
* $n_i$ = number of observations in group $i$
* $k$ = number of groups

4. H follows approximately a **chi-square distribution** with $k-1$ degrees of freedom.

**Python Example:**

```python
from scipy.stats import kruskal

city_a = [22, 23, 21, 24, 25]
city_b = [30, 29, 28, 32, 31]
city_c = [26, 27, 25, 28, 26]

stat, p = kruskal(city_a, city_b, city_c)
print("H-statistic:", stat, "p-value:", p)
```

**Interpretation:**

* Small p-value → at least one group differs in median ranks.

Here’s a structured **Friedman Test component** in the same style as your Kruskal-Wallis section:

### 1.4. Friedman Test (More than Two Related Groups)

**Purpose:** Non-parametric alternative to **repeated-measures ANOVA**. Compares **median ranks across related conditions**.

**Example Scenario:** Measure stress levels in the same participants at three different time points (Time 1, Time 2, Time 3) where distributions are skewed.

#### Steps:

1. For each participant, **rank the scores across conditions**.
2. Compute the **sum of ranks for each condition** ($R\_j$).
3. Compute Friedman statistic:

$$
\chi^2_F = \frac{12}{n k (k+1)} \sum_{j=1}^{k} R_j^2 - 3 n (k+1)
$$

* $n$ = number of subjects
* $k$ = number of conditions
* $R\_j$ = sum of ranks for condition $j$

4. $\chi^2\_F$ follows approximately a **chi-square distribution** with $k-1$ degrees of freedom.

**Python Example:**

```python
from scipy import stats

time1 = [5, 6, 7, 6, 5]
time2 = [6, 7, 8, 7, 6]
time3 = [7, 8, 9, 8, 7]

stat, p = stats.friedmanchisquare(time1, time2, time3)
print("Friedman Test:", stat, "p-value:", p)
```

**Interpretation:**

* Small p-value → at least one time point differs in median ranks.
* Post-hoc tests (e.g., Nemenyi test) can identify which pairs of conditions differ.

## 2. Goodness of Fit / Distribution

Goodness-of-fit (GOF) tests are used to determine **how well a sample matches a theoretical or expected distribution**.
They are crucial in both statistics and data science because many methods (e.g., regression, ANOVA) **assume specific distributions**.
If data deviate significantly, using the wrong assumptions can lead to misleading conclusions.

### 2.1. Chi-Square Goodness of Fit

**Purpose / Context:**

* Tests whether **categorical observed frequencies** match **expected frequencies**.
* Useful for discrete events, survey responses, or any counts.
* Non-parametric because it works with **counts** rather than raw continuous values.

**When to Use:**

* Observations are **categorical**.
* You have a hypothesized distribution of expected frequencies (e.g., uniform, weighted).

**Example Scenario:**
Check if a six-sided die is fair. If rolled 70 times, do the observed counts match the expected uniform distribution (≈11.67 per side)?

**Python Example:**

```python
from scipy import stats

observed = [7, 25, 10, 10, 9, 9]  # sum = 70
expected = [11.67, 11.67, 11.67, 11.67, 11.67, 11.67]  # sum ≈ 70.02

# Scale expected to exactly match observed sum
expected_scaled = [x * sum(observed) / sum(expected) for x in expected]

stat, p = stats.chisquare(observed, f_exp=expected_scaled)
print("Chi-Square GOF:", stat, "p-value:", p)
Chi-Square GOF: 18.799999999999997 
p-value: 0.002094146814625285
```

**Interpretation:**

* **Small p-value (<0.05)** → observed frequencies significantly deviate from expected → die may not be fair.
* **Large p-value** → no significant deviation → data are consistent with expected frequencies.

---

### 2.2. Kolmogorov–Smirnov Test (1-sample)

**Purpose / Context:**

* Tests whether a **continuous sample** comes from a specified **reference distribution** (e.g., normal, uniform).
* Measures the **maximum distance between the empirical cumulative distribution function (ECDF) of the sample and the CDF of the reference**.
* Non-parametric because it does **not assume a particular form of the sample distribution**.

**When to Use:**

* Sample is **continuous**.
* You want to verify if it follows a known theoretical distribution.

**Example Scenario:**
Check whether a dataset of exam scores is normally distributed (needed for parametric analyses like t-tests).

**Python Example:**

```python
import numpy as np
from scipy import stats

# Generate normal data
data = np.random.normal(50, 10, 100)  # mean=50, std=10, n=100

stat, p = stats.kstest(data, 'norm', args=(np.mean(data), np.std(data, ddof=1)))
print("Kolmogorov-Smirnov:", stat, "p-value:", p)
```

**Interpretation:**

* **Small p-value (<0.05)** → sample distribution significantly differs from reference → normality assumption violated.
* **Large p-value** → sample distribution is consistent with reference → normality assumption plausible.

**Notes / Limitations:**

* Very sensitive to **large sample sizes** (may detect trivial deviations).
* For small samples, may lack power to detect deviations.
* Often used alongside **graphical checks** (histograms, Q-Q plots) for a more intuitive assessment.

---

This version provides **theoretical context, clear explanation of use, and practical examples** for both Chi-square GOF and Kolmogorov–Smirnov tests.

If you want, I can **also add a small section on visualizing GOF using histograms and ECDF plots** to complement these tests.


# Summary

| Test                 | Purpose                          | Parametric Equivalent   | Why Use Non-Parametric?                      |
| -------------------- | -------------------------------- | ----------------------- | -------------------------------------------- |
| Mann–Whitney U       | Compare 2 independent groups     | Independent *t*-test    | Skewed data, ordinal, small n, outliers      |
| Wilcoxon Signed-Rank | Compare 2 related groups         | Paired *t*-test         | Paired samples not normal                    |
| Kruskal–Wallis H     | Compare >2 independent groups    | One-way ANOVA           | Non-normal distributions, ordinal ranks      |
| Friedman Test        | Compare >2 related groups        | Repeated-measures ANOVA | Non-normal, ordinal repeated measures        |
| Chi-Square GOF       | Observed vs expected frequencies | —                       | Works on counts, not distributions           |
| Kolmogorov–Smirnov   | Sample vs reference distribution | —                       | Distribution-free comparison                 |
| Runs Test            | Randomness in sequence           | —                       | No distribution assumed, sequence-based test |


# Key Takeaways

* Use **parametric tests** when assumptions are met → more statistical power.
* Use **non-parametric tests** when data violate assumptions (ordinal, skewed, small n, outliers).
* Non-parametric tests are more **robust**, but generally less **powerful** (higher chance of Type II error).
