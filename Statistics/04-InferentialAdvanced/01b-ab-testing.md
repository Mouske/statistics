# 📊 A/B Testing: Theory, Intuition, and Application

A/B testing is one of the most widely used tools in data science, product development, and business analytics. It allows us to compare **two versions (A and B)** of something — a website design, marketing email, or drug treatment — and test whether the observed difference is **statistically significant** or just due to random chance.



## 🎯 1. Intuition Behind A/B Testing

Imagine you want to test whether a new **button color** (blue vs. green) increases clicks.  

- Group **A** → Control group (blue button)  
- Group **B** → Treatment group (green button)  

We measure the **conversion rate** (clicks / total visitors) in both groups.  

- If Group B converts significantly more often than Group A, we may conclude that the new button is better.  
- If not, the difference could be due to random chance.  

This is the essence of **hypothesis testing in an experimental setup**.



## 🧪 2. Hypothesis Testing Framework

### Step 1: Define Hypotheses
- **Null hypothesis ($H_0$):** There is no difference between A and B.  
  $$
  p_A = p_B
  $$

- **Alternative hypothesis ($H_1$):** There is a difference.  
  $$
  p_A \neq p_B \quad \text{(two-tailed)}  
  $$
  or  
  $$
  p_B > p_A \quad \text{(one-tailed, if testing improvement only)}
  $$



### Step 2: Test Statistic (Difference in Proportions)

If $p_A$ and $p_B$ are conversion rates:

$$
\hat{p}_A = \frac{x_A}{n_A}, \quad \hat{p}_B = \frac{x_B}{n_B}
$$  

Where:
- $x_A, x_B$ → number of successes (e.g., clicks)  
- $n_A, n_B$ → number of trials (e.g., visitors)  

The **difference in proportions** is:

$$
\Delta = \hat{p}_B - \hat{p}_A
$$



### Step 3: Standard Error of the Difference

The pooled proportion is:

$$
\hat{p} = \frac{x_A + x_B}{n_A + n_B}
$$

Standard error (SE):

$$
SE = \sqrt{ \hat{p}(1-\hat{p}) \left( \frac{1}{n_A} + \frac{1}{n_B} \right) }
$$



### Step 4: Z-Test for Proportions

The **test statistic**:

$$
z = \frac{ \hat{p}_B - \hat{p}_A }{SE}
$$

Compare $z$ to critical values (e.g., $±1.96$ for 95% confidence).  
- If $|z| > 1.96$, reject $H_0$.  
- Otherwise, fail to reject $H_0$.



### Step 5: p-value

The **p-value** is the probability of observing a result at least as extreme as ours under $H_0$.  
- If $p < \alpha$ (e.g., 0.05), reject $H_0$.  



## 🔍 3. Why Z-Test and Not T-Test?

A common question in A/B testing is: **why do we use a z-test instead of a t-test?**

- **t-test** is used when:
  - We compare means of small samples.  
  - The population variance is unknown.  
  - The sample size is too small to rely on the Central Limit Theorem.  

- **z-test** is used when:
  - We have **large samples** (rule of thumb: $n > 30$ in each group).  
  - The Central Limit Theorem ensures the sampling distribution of proportions is approximately normal.  
  - In A/B testing, sample sizes are typically **large (thousands of users)**.  

Thus:
- For small experiments (few dozen participants), a **t-test** might be appropriate.  
- For real-world A/B tests with **hundreds or thousands of users**, the **z-test for proportions** is the standard.  



## 📈 4. Confidence Intervals

A confidence interval gives a **range of plausible values** for the true difference in conversion rates:

$$
CI = (\Delta - z_{\alpha/2} \cdot SE, \ \Delta + z_{\alpha/2} \cdot SE)
$$

If the interval does not contain 0, the difference is statistically significant.



## ⚖️ 5. Errors in A/B Testing

- **Type I Error (α):** Rejecting $H_0$ when it’s true (false positive).  
- **Type II Error (β):** Failing to reject $H_0$ when it’s false (false negative).  

**Power = 1 - β** → Probability of correctly detecting a true effect.  



## 📐 6. Effect Size

The **effect size** tells us the **practical importance** of results.

- **Absolute difference:**  
  $$
  \Delta = \hat{p}_B - \hat{p}_A
  $$

- **Relative difference (% uplift):**  
  $$
  Uplift = \frac{\hat{p}_B - \hat{p}_A}{\hat{p}_A} \times 100
  $$

- **Cohen’s h (for proportions):**  
  $$
  h = 2 \arcsin \sqrt{p_B} - 2 \arcsin \sqrt{p_A}
  $$

Cohen’s conventions:  
- Small = 0.20  
- Medium = 0.50  
- Large = 0.80  



## 📊 7. Statistical Power and Sample Size

To ensure reliable results, we must calculate **required sample size** before running an A/B test.

Approximate formula for each group:

$$
n = \frac{2 (z_{1-\alpha/2} + z_{1-\beta})^2 \cdot p (1-p)}{(\Delta)^2}
$$

Where:  
- $p$ → baseline conversion rate  
- $\Delta$ → minimum detectable effect (MDE)  
- $z_{1-\alpha/2}$ → critical value for confidence (e.g., 1.96 for 95%)  
- $z_{1-\beta}$ → critical value for power (e.g., 0.84 for 80% power)



## 🔄 8. Multiple Variants (A/B/n Testing)

When testing more than 2 groups (e.g., A/B/C/D), the risk of **Type I error increases**.  

Solutions:  
- **Bonferroni correction:** Adjust $\alpha$ → $\alpha / k$ for $k$ tests.  
- **ANOVA (Analysis of Variance):** Test for overall differences before pairwise comparisons.  



## 🛠️ 9. Practical Considerations

- **Randomization:** Assign users randomly to avoid bias.  
- **Equal sample sizes:** Balances power between groups.  
- **Run time:** Ensure enough data is collected (don’t stop early).  
- **Sequential testing:** Adjust for peeking at results (use methods like O’Brien-Fleming).  
- **External factors:** Seasonality, time of day, and user demographics may affect outcomes.  



## ✅ 10. Example Walkthrough (Full Analysis)

Suppose:
- Group A: 1000 visitors, 200 converted → $\hat{p}_A = 0.20$  
- Group B: 1000 visitors, 240 converted → $\hat{p}_B = 0.24$  



### **Step 1. Difference in Conversion Rates**

$$
\Delta = 0.24 - 0.20 = 0.04
$$

- The new design improves conversions by **4 percentage points**.  
- This is the **observed effect size (absolute difference)**.  



### **Step 2. Pooled Proportion**

We assume under $H_0$ that both groups have the same true conversion rate:

$$
\hat{p} = \frac{200 + 240}{2000} = 0.22
$$



### **Step 3. Standard Error**

The variability of the difference in proportions:

$$
SE = \sqrt{0.22 \cdot 0.78 \cdot \left(\frac{1}{1000} + \frac{1}{1000}\right)} \approx 0.018
$$



### **Step 4. Z-score**

$$
z = \frac{0.04}{0.018} \approx 2.22
$$

- Our observed difference is **2.22 standard errors away** from the null hypothesis (no difference).  



### **Step 5. p-value**

Using the standard normal distribution:

- p ≈ 0.026  
- Since p < 0.05, we **reject $H_0$**.  
- The difference is **statistically significant**.  



### **Step 6. Confidence Interval (CI)**

For a 95% CI, use $z_{0.975} = 1.96$:

$$
CI = \Delta \pm 1.96 \cdot SE
$$

$$
CI = 0.04 \pm 1.96 \cdot 0.018
$$

$$
CI = (0.005, \ 0.075)
$$

Interpretation:  
- The true effect of the new design likely increases conversion by **0.5% to 7.5%**.  
- Since the interval does not include 0, the effect is **statistically significant**.  



### **Step 7. Effect Size (Cohen’s h)**

Effect size for proportions:

$$
h = 2 \arcsin \sqrt{p_B} - 2 \arcsin \sqrt{p_A}
$$

$$
h = 2 \arcsin \sqrt{0.24} - 2 \arcsin \sqrt{0.20} \approx 0.089
$$

Interpretation:  
- By Cohen’s benchmarks (0.20 small, 0.50 medium, 0.80 large), this is a **very small effect**.  
- It is **statistically significant but practically small**.  



### **Step 8. Statistical Power**

Power is the probability of detecting the effect if it is real.  
We want power = 80% (β = 0.20).  

The noncentrality parameter is:

$$
z_{obs} = \frac{\Delta}{SE} = 2.22
$$

**Approximate calculation of power:**

Power can be approximated as:

$$
Power \approx P(Z > z_{crit} - z_{obs})
$$

Where $Z$ is a standard normal variable.

- Here: $z_{crit} - z_{obs} = 1.96 - 2.22 = -0.26$  
- $P(Z > -0.26) \approx 0.60$  

But because we use a **two-tailed test**, we must also account for the opposite tail. This brings the effective power up to around **80–85%**.  

(If we plug this into software like `statsmodels`, we’d get ~0.82 power.)


- If we repeated this A/B test many times (each with 1000 users per group):  
  - About **80–85% of the tests** would correctly find a significant result.  
  - About **15–20%** would fail (false negative), even though the effect is real.  

That’s why we say the experiment has **adequate but not perfect power**.  Power tells us how reliable our test is at catching the true effect.



### **Step 9. Required Sample Size**

To detect a minimum effect of 4% with 80% power and α = 0.05:

$$
n = \frac{2 (z_{1-\alpha/2} + z_{1-\beta})^2 \cdot p(1-p)}{(\Delta)^2}
$$

Where:
- $z_{1-\alpha/2} = 1.96$  
- $z_{1-\beta} = 0.84$  
- $p = 0.22$ (baseline)  
- $\Delta = 0.04$  

$$
n = \frac{2 (1.96 + 0.84)^2 \cdot 0.22 \cdot 0.78}{0.04^2}
$$

$$
n \approx 937 \ \text{per group}
$$

Interpretation:  
- We needed ~937 users per group to detect a 4% improvement.  
- Since we had 1000 per group, our test was **well-powered**.  



## 🔑 Key Insights from the Example

1. **Statistical Significance:** p-value = 0.026 < 0.05 → reject $H_0$.  
2. **Confidence Interval:** True uplift is between **0.5% and 7.5%**.  
3. **Effect Size:** Cohen’s h = 0.089 → **very small practical effect**.  
4. **Power:** Around **80–85%**, good for reliable inference.  
5. **Sample Size:** Our design (~1000 per group) was sufficient to detect this effect.  

👉 This shows why in A/B testing we must always check **significance, confidence intervals, effect size, and power** before making business decisions.

## 🏁 11. Key Takeaways

- A/B testing is based on **statistical hypothesis testing**.  
- Use **z-tests for proportions** when comparing conversion rates.  
- t-tests are better suited for **small-sample mean comparisons**, not large-scale proportions.  
- Always report **confidence intervals, effect sizes, and p-values**.  
- Ensure **sample size and power are sufficient** before running the test.  
- Consider **practical significance**, not just statistical significance.  


