# Unit 5 — Relationships Between Variables

This unit explores how variables relate to one another using **correlation and regression methods**. It also introduces useful extensions like regularization, Bayesian approaches, and non-parametric alternatives for correlation.



## 1. Correlation

Correlation measures the **strength and direction** of the relationship between two variables.  

- Positive correlation → as one increases, the other tends to increase (e.g., hours studied and exam scores).  
- Negative correlation → as one increases, the other tends to decrease (e.g., exercise frequency and body fat).  
- No correlation → no clear pattern between the two variables.  

⚠️ **Warning:**  
Correlation does **not** imply causation. Sometimes two variables move together because of a third hidden variable or pure coincidence. This is called [**spurious correlation**](https://www.tylervigen.com/spurious-correlations).  
*Example:* Ice cream sales and drowning deaths rise together, but the real cause is **hot weather** — not ice cream.  



### 1.1 Pearson Correlation (r)

Pearson’s correlation measures the **linear relationship** between two continuous variables.

**Formula:**  

$$
r = \frac{\sum (X_i - \bar{X})(Y_i - \bar{Y})}{\sqrt{\sum (X_i - \bar{X})^2 \sum (Y_i - \bar{Y})^2}}
$$

- Values range between **-1 and +1**.  
  - **+1** → perfect positive linear relationship  
  - **-1** → perfect negative linear relationship  
  - **0** → no linear relationship  

**Example:**  
- Hours studied (X) vs. exam scores (Y) → r = 0.85 → strong positive linear relationship.  

**Assumptions:** Both variables are continuous, approximately normal, linear, and without extreme outliers.  



### 1.2 Spearman Correlation (ρ)

Spearman’s correlation is a **non-parametric alternative** that measures whether two variables move in the **same direction overall** (monotonic trend), even if not linearly.

**Formula:**  

$$
\rho = 1 - \frac{6 \sum d_i^2}{n(n^2 - 1)}
$$

where \(d_i\) = difference in ranks of paired observations.  

**Example:**  
- Survey responses ranked from "strongly disagree" to "strongly agree."  
- Age vs. social media use may show a monotonic trend: younger people use TikTok more, older people use Facebook more.  

**Intuition:**  
- Focuses on **ranks**, not actual values.  
- Answers: *“As X increases, does Y generally go up or down?”*  
- Useful when data is ordinal, non-normal, or has outliers.  



## 2. Testing Significance of Correlations

We want to know if a correlation is **statistically significant**.

**Test statistic for Pearson correlation:**  

$$
t = \frac{r \sqrt{n-2}}{\sqrt{1-r^2}}
$$

Degrees of freedom:  

$$
df = n - 2
$$

- p-value < 0.05 → correlation is unlikely due to chance.  

**Example:**  
- r = 0.30 with n = 100 → likely significant.  
- r = 0.30 with n = 10 → probably not significant.  

**Intuition:** Significance tells us whether the observed trend is **reliable** or could have happened randomly.  



## 3. Simple Linear Regression

Regression goes further than correlation: it provides a **predictive equation**.

**Equation:**

$$
Y = \beta_0 + \beta_1 X + \epsilon
$$

- $\beta_0$: intercept (value of Y when X = 0)  
- $\beta_1$: slope (change in Y for each unit increase in X)  
- $\epsilon$: error term  

**Example:**  
- Predict exam score (Y) from study hours (X):  
  - \(Score = 50 + 5 \times (Hours)\)  
  - Each extra study hour → expected score increases by 5 points.  

**Assumptions:** Linearity, independence, homoscedasticity, normally distributed errors.  

**Intuition:** The regression line is the “best fit” through the data points.

![linear-ref-gif](assets/linear-reg.gif)

Resources:   
https://www.datacamp.com/tutorial/simple-linear-regression  
https://www.youtube.com/watch?v=HYgHKxWs1b4  
https://medium.com/analytics-vidhya/simple-linear-regression-cost-function-gradient-descent-50c5ed085770


## 4. Multiple Regression (Overview)

Multiple regression includes several predictors:

$$
Y = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \dots + \beta_p X_p + \epsilon
$$

**Example:**  
- Predict house price using size, number of bedrooms, and neighborhood.  
- Each coefficient shows the effect of that variable **controlling for the others**.  

![multiple-ref-gif](assets/multiple-reg.png)

**Challenges:**  
- **Multicollinearity**: predictors are correlated with each other.  
- **Overfitting**: too many predictors fit noise instead of signal.  

resources:  
https://paravisionlab.co.in/multiple-linear-regression/

## 5. Regularization

Regularization is a technique in regression to **prevent overfitting**, which occurs when the model learns not only the true signal but also the noise in the data.  

- **Why it matters:**  
  - When you have many predictors (features), the regression model may assign **very large coefficients** to some features, fitting the noise rather than the general trend.  
  - Regularization adds a **penalty** to the magnitude of coefficients to keep them small and the model simpler.

Full example here:  
https://www.datacamp.com/tutorial/tutorial-lasso-ridge-regression

### Types of Regularization

1. **Ridge Regression (L2 penalty)**  
   - Penalizes the **sum of squares** of the coefficients.  
   - Shrinks all coefficients toward zero but none become exactly zero.  
   - Useful when **all predictors are expected to have some effect**, but you want to reduce extreme weights.  

   **Formula:**  

   $$
   \text{minimize} \quad \sum_i (y_i - \hat{y}_i)^2 + \lambda \sum_j \beta_j^2
   $$

   - $\lambda$ is the **regularization parameter**: higher $\lambda$ → stronger penalty → smaller coefficients.  

   **Example:**  
   - Predicting house prices using many correlated features (size, bedrooms, bathrooms, location scores, etc.).  
   - Ridge regression reduces the influence of correlated features to stabilize predictions.

2. **Lasso Regression (L1 penalty)**  
   - Penalizes the **sum of absolute values** of the coefficients.  
   - Some coefficients can shrink exactly to **zero**, effectively performing **feature selection**.  

   **Formula:**  

   $$
   \text{minimize} \quad \sum_i (y_i - \hat{y}_i)^2 + \lambda \sum_j |\beta_j|
   $$

   **Example:**  
   - Same house price example, but you have dozens of optional features (e.g., number of fireplaces, pool size, garden size).  
   - Lasso automatically removes features with little predictive value, keeping the model simpler.  


**Intuition:**  
- Regularization keeps models **generalizable**, reducing overfitting.  
- Think of it as a “soft constraint” on the model: the model can still fit the data, but **large swings in coefficients are discouraged**.  
- Lasso additionally helps with **variable selection**, which is useful when you have too many features.


## 6. Bayesian Approaches

Bayesian regression uses **Bayes’ theorem** to combine **prior knowledge** about coefficients with **observed data** to estimate **posterior distributions**.  

The general Bayes’ theorem formula is:

$$
P(A|B) = \frac{P(B|A) \cdot P(A)}{P(B)}
$$

- \(P(A|B)\) → posterior probability: probability of hypothesis \(A\) (coefficient value) given observed data \(B\)  
- \(P(B|A)\) → likelihood: probability of observing the data if \(A\) is true  
- \(P(A)\) → prior: your belief about \(A\) before seeing the data  
- \(P(B)\) → evidence: total probability of observing the data  

In **Bayesian regression**, \(A\) represents possible values of a coefficient ($\beta$) and \(B\) is the observed dataset.

- Unlike classical regression, which gives a single point estimate for each coefficient, Bayesian regression provides a **range of probable values** and **uncertainty estimates**.  


### How it works

1. **Prior distribution:** represents what you believe about a coefficient before seeing data.  
   - Example: You might expect that each extra hour of study increases scores by around 5 points.

2. **Likelihood:** how likely the observed data are for a particular coefficient value.  

3. **Posterior distribution:** updated belief after observing the data, calculated using Bayes’ theorem.  
   - Example: After collecting exam scores, the posterior for $\beta_1$ might be: most likely 5.1, with 95% probability between 4.8 and 5.4.

**Intuition:**  
- Bayesian regression **quantifies uncertainty** rather than giving a single fixed estimate.  
- It is especially useful when:  
  - Data is limited (small sample size).  
  - You have **prior knowledge** to incorporate.  
  - You want **probabilistic predictions** instead of point estimates.


### Example

Suppose you want to predict test scores from study hours:  

- **Classical regression:** β₁ = 5 → each hour increases score by 5 points.  
- **Bayesian regression:** β₁ has **posterior distribution**, e.g., 95% of the time β₁ is between 4.8 and 5.3 → reflects uncertainty.

**Benefit:** If you have only 10 students, the posterior is wider, reflecting less certainty in the estimate.

**Visualization Tip:** Bayesian regression results are often plotted as a **distribution curve** for each coefficient, showing the most likely value and the uncertainty range.

## 7. Interpretation and Assumptions Summary

| Method                  | Key Output       | Assumptions                                      | Example / Intuition |
|-------------------------|----------------|-------------------------------------------------|------------------|
| Pearson correlation      | r (-1 to 1)    | Continuous, linear, normal, no outliers        | Linear trend: “more hours → higher scores” |
| Spearman correlation     | ρ (-1 to 1)    | Ordinal/non-normal, monotonic                  | Rank trend: “older → less social media use” |
| Simple Linear Regression | β₀, β₁, R²     | Linearity, independence, homoscedasticity, normality | Predict outcome from one variable |
| Multiple Regression      | β₀…βp, R²      | Same as simple + check multicollinearity       | Predict outcome from several factors |
| Regularized Regression   | Penalized β    | Same as multiple regression                    | Prevents overfitting |
| Bayesian Regression      | Posterior distributions | Assumptions embedded in prior/model        | Probabilistic estimates |



## Key Intuitions

- **Correlation** → measures association (beware spurious correlation!).  
- **Spearman** → robust alternative when data is ordinal, non-normal, or contains outliers.  
- **Regression** → prediction and effect size.  
- **Multiple regression** → accounts for multiple factors simultaneously.  
- **Regularization & Bayesian approaches** → handle complex or uncertain data.
