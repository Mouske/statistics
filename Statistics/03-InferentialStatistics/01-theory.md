# 📘 Unit 3: Inferential Statistics  

Inferential statistics allows us to **draw conclusions about a population** based on a **sample of data**.  
While descriptive statistics summarizes what we *have*, inferential statistics helps us make predictions, generalizations, and decisions beyond the data at hand.  



## 1. Why Inferential Statistics Matters  

- **Real-world limitation:** We rarely have access to an entire population (e.g., all Titanic passengers, every customer of Amazon, or all voters in a country).  
- **Solution:** We take **samples** and use statistical methods to estimate population characteristics and test hypotheses.  
- **Applications:**  
  - Predicting election results based on surveys.  
  - Testing effectiveness of new medicines in clinical trials.  
  - Evaluating if marketing campaigns significantly change customer behavior.  



## 2. Sampling and Estimation  

### Sampling  
- A **sample** is a subset of the population.  
- Good samples should be **representative** to avoid bias.  

### Point Estimates  
- A **point estimate** is a single value used to estimate a population parameter.  
- Example: The mean age of Titanic passengers in a sample is used to estimate the mean age of the entire passenger population.  

### Confidence Intervals (CI)  
A **confidence interval** gives a range of plausible values for a population parameter.  

**Formula (95% CI for mean, population SD unknown):**  
$$
CI = \bar{x} \pm t^* \cdot \frac{s}{\sqrt{n}}
$$  
- $\bar{x}$ = sample mean  
- $s$ = sample standard deviation  
- $n$ = sample size  
- $t^*$ = critical value from the t-distribution  

**Example:**  
If the average age of a sample of Titanic passengers is 30 with SD = 14 and n = 50:  
$$
CI = 30 \pm 2.009 \cdot \frac{14}{\sqrt{50}} \approx (26.0, 34.0)
$$  
Interpretation: We are 95% confident that the **true population mean age** lies between 26 and 34.  

#### Confidence Intervals with Different Values

Yes, if you change the values of $\bar{x}$ (mean), $s$ (standard deviation), $n$ (sample size), or $t^*$ (confidence level), the **confidence interval (CI)** will change.  

Let’s look at how each factor affects the interval:  



### 1. Changing the Sample Mean $\bar{x}$  
The CI is always centered around the sample mean.  
- If $\bar{x}$ increases, the whole interval shifts upward.  
- **Example:** If $\bar{x} = 35$ (instead of 30), then:  
  $$
  CI = 35 \pm 2.009 \cdot \frac{14}{\sqrt{50}} \approx (31.0, 39.0)
  $$  



### 2. Changing the Standard Deviation $s$  
Larger variability in the data → wider confidence interval.  
- **Example:** With $\bar{x}=30$, $s=20$, $n=50$:  
  $$
  CI = 30 \pm 2.009 \cdot \frac{20}{\sqrt{50}} \approx (24.3, 35.7)
  $$  
- Compare this to $s=14$: the interval is much tighter (26.0–34.0).  



### 3. Changing the Sample Size $n$  
Bigger sample → smaller standard error → narrower interval.  
- **Example:** With $\bar{x}=30$, $s=14$, but $n=200$:  
  $$
  CI = 30 \pm 1.972 \cdot \frac{14}{\sqrt{200}} \approx (28.1, 31.9)
  $$  
- Notice how much narrower it gets when $n$ grows.  



### 4. Changing the Confidence Level (thus $t^*$)  
Higher confidence → wider interval (more certainty requires more “room”).  
- **Example:** For $\bar{x}=30$, $s=14$, $n=50$:  
  - At 90% confidence ($t^* \approx 1.676$):  
    $$
    CI \approx (26.7, 33.3)
    $$  
  - At 99% confidence ($t^* \approx 2.678$):  
    $$
    CI \approx (25.3, 34.7)
    $$  



### ✅ Summary
- Increasing $\bar{x}$ shifts the interval.  
- Increasing $s$ makes the interval wider.  
- Increasing $n$ makes the interval narrower.  
- Increasing confidence level makes the interval wider.  



## 3. Hypothesis Testing

### Core Idea  
Hypothesis testing lets us formally evaluate claims about a **population parameter** using data from a sample.  

- **Null Hypothesis ($H_0$):** The default assumption of no difference or no effect.  
- **Alternative Hypothesis ($H_1$):** The competing claim that a difference or effect exists.  



### Example: Is the average age of Titanic passengers equal to 28?

**Step 1. Define hypotheses**  
- $H_0: \mu = 28$ (The true mean age is 28)  
- $H_1: \mu \neq 28$ (The true mean age is not 28)  

This is a **two-sided (two-tailed) test**, because we are checking whether the mean is **either less than or greater than** 28.  
- If we only cared about “older than 28,” we would use a **one-sided (one-tailed) test** with $H_1: \mu > 28$.  
- If we only cared about “younger than 28,” we would use $H_1: \mu < 28$.  

So, **two-sided = testing for any deviation**, while **one-sided = testing in a specific direction**.



**Step 2. Choose a significance level ($\alpha$)**  
- We select $\alpha = 0.05$ (5%).  
- This means we allow a 5% chance of rejecting $H_0$ incorrectly (Type I error).



**Step 3. Collect data**  
- From the Titanic dataset, we use all available passenger ages.  
- $n \approx 714$ (sample size with known ages).  
- Sample mean $\bar{x} \approx 29.7$.  
- Sample standard deviation $s \approx 14.5$.  



**Step 4. Compute the test statistic (One-Sample t-Test)**  
A **one-sample t-test** is used when:  
- You compare the sample mean to a **single hypothesized population mean** ($\mu_0$).  
- The population standard deviation is **unknown** (which is almost always the case).  

Formula:  
$$
t = \frac{\bar{x} - \mu_0}{s / \sqrt{n}}
$$  

Here:  
- $\bar{x} = 29.7$  
- $\mu_0 = 28$  
- $s = 14.5$  
- $n = 714$  

Result: $t \approx 3.13$.  

**Other t-tests include:**  
- **Two-sample t-test (independent):** Compare means of two different groups (e.g., male vs female ages).  
- **Paired t-test (dependent):** Compare means of the same group measured twice (before/after treatment).  



**Step 5. The t-Distribution with $n-1$ Degrees of Freedom**  
- The **t-distribution** is similar to the normal distribution but has **heavier tails**, meaning it allows for more variability (important with small samples).  
- As sample size increases, the t-distribution approaches the normal distribution.  
- The “degrees of freedom” (df) in a one-sample t-test is $n - 1$, where $n$ is the sample size.  
  - Here: df = 713.  
  - With such a large df, the t-distribution is almost identical to the normal distribution.



**Step 6. Find the p-value**  
- Using the t-distribution (df = 713), the two-sided p-value for $t = 3.13$ is about **0.0018**.  



**Step 7. Decision**  
- Since p = 0.0018 < 0.05, we **reject $H_0$**.  
- There is strong evidence that the mean age of Titanic passengers is not 28.  



### Confidence Interval Connection  
A 95% confidence interval for the mean is approximately:  
$$
(28.6, 30.8)
$$  
Since 28 lies **outside** the interval, this matches our decision to reject $H_0$.  



### Errors in Hypothesis Testing  

- **Type I Error (False Positive):** Rejecting $H_0$ when it is actually true.  
  - Example: Concluding Titanic mean age ≠ 28 when it really is 28.  
  - Probability = $\alpha$ (chosen as 0.05).  

- **Type II Error (False Negative):** Failing to reject $H_0$ when $H_1$ is true.  
  - Example: Concluding Titanic mean age = 28 when it’s actually 30.  
  - Probability = $\beta$ (depends on sample size and effect size).  

- **Power of the Test:** $1 - \beta$, the probability of correctly rejecting $H_0$ when $H_1$ is true.  
  - Larger sample size = higher power.  



### Interpretation and Takeaways  
- We found statistical evidence that the true mean age differs from 28.  
- However, the difference (29.7 vs 28) is **small in practice**.  
- With large samples, even minor differences can become statistically significant.  
- Always check both:  
  - **Statistical significance** (p-values, confidence intervals)  
  - **Practical significance** (effect size, context)  

Resource: https://datatab.net/tutorial/hypothesis-testing


## ✅ Key Takeaways  

- Inferential statistics **extends findings** from a sample to a population.  
- **Confidence intervals** quantify uncertainty around estimates.  
- **Hypothesis testing** provides a structured framework to validate claims.  
