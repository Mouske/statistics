# 📊 Unit 2 — Probability & Distributions

In this unit, we introduce **probability theory** and **statistical distributions**, which are the backbone of inferential statistics.  

Understanding probability allows us to quantify uncertainty and make informed decisions based on data. Distributions help us model how real-world phenomena behave, such as predicting survival probabilities on the Titanic, customer purchases, or stock price movements.



## 🔹 1. Why Probability and Distributions Matter

- **Decision-making under uncertainty:** Probability lets you estimate the chance of events happening and helps plan accordingly.  
  *Example:* A company launching a new product may use probability to estimate the chance of reaching sales targets.  

- **Modeling real-world phenomena:** Many natural and social processes follow specific patterns that can be described using distributions.  
  *Example:* Heights of adults, test scores, and daily website visits often follow a Normal or Poisson distribution.  

- **Foundation for inferential statistics:** Hypothesis tests, confidence intervals, A/B tests, and predictive models all rely on probability and understanding distributions.  



## 🔹 2. Probability Basics

### Events and Sample Space
- The **sample space (S)** is all possible outcomes of an experiment.  
  *Example:* Rolling a 6-sided die → {1, 2, 3, 4, 5, 6}.  

- An **event (E)** is a subset of the sample space.  
  *Example:* Rolling an even number → {2, 4, 6}.  

### Probability Rules
- Probability is always between 0 and 1:  
  $$
  0 \le P(E) \le 1
  $$  

- The probability of all outcomes in the sample space is 1:  
  $$
  P(S) = 1
  $$  

- Complement rule:  
  $$
  P(E^c) = 1 - P(E)
  $$  
  *Example:* If the probability of rain is 0.2, the probability it does not rain is 0.8.  

- Addition rule (for mutually exclusive events):  
  $$
  P(A \cup B) = P(A) + P(B)
  $$  
  *Example:* Probability of rolling a 2 or 5 on a die → $1/6 + 1/6 = 1/3$.  

- Multiplication rule (for independent events):  
  $$
  P(A \cap B) = P(A) \times P(B)
  $$  
  *Example:* Probability of flipping two heads in a row → $0.5 \times 0.5 = 0.25$.  

### Conditional Probability
- Sometimes the probability of an event depends on another event:  
  $$
  P(A|B) = \frac{P(A \cap B)}{P(B)}
  $$  

*Example:* In the Titanic dataset, suppose 60% of passengers are male and 30% of all passengers are male and survived. Then the probability a male passenger survived is:  
$$
P(\text{Survived | Male}) = 0.30 / 0.60 = 0.50
$$  

**Intuition:** Conditional probability allows us to focus on a subgroup and understand likelihoods in context.



## 🔹 3. Random Variables (RVs)

A **random variable** is a numeric representation of outcomes in a random process. It allows us to describe, summarize, and model uncertainty mathematically.  

- **Discrete Random Variables:** Take **countable values** (often integers).  
  *Example:* Number of siblings aboard the Titanic (0, 1, 2, ...).  
  - You can list all possible outcomes.  
  - Probabilities are assigned to each possible value.  

- **Continuous Random Variables:** Take **any value within a range** (can be decimals).  
  *Example:* Age of passengers or ticket Fare.  
  - Infinite possibilities within an interval.  
  - Probabilities are calculated over ranges, not individual points.  

**Key Difference:**  
- Discrete = countable, often finite outcomes (like dice rolls, number of customers).  
- Continuous = uncountable, infinite possibilities within a range (like height, weight, or temperature).  

- **Expected Value (Mean):** The “average outcome” we expect if we repeated the experiment many times.  
$$
E[X] = \sum x_i P(x_i) \quad (\text{for discrete RVs})
$$  
*Example:* Rolling a fair die:  
$$
E[X] = \frac{1+2+3+4+5+6}{6} = 3.5
$$  

- **Variance:** Measures how spread out the values are around the mean.  
$$
Var(X) = E[(X - \mu)^2]
$$  
*Example:* If average Age = 30, variance tells us whether passengers’ ages are mostly near 30 or widely spread.  

**Why it matters:** Random variables let us describe data mathematically, predict outcomes, and quantify uncertainty.



## 🔹 4. Key Probability Distributions

Distributions describe how values of a random variable are likely to occur.

### 4.1 Continuous Distributions

- **Normal (Gaussian) Distribution:** Bell-shaped, symmetric, defined by mean (μ) and standard deviation (σ).  
$$
f(x) = \frac{1}{\sigma \sqrt{2\pi}} e^{-\frac{(x-\mu)^2}{2\sigma^2}}
$$  
*Example:* Adult human heights or log-transformed Titanic fares approximate Normal.  

- **Uniform Distribution:** All outcomes equally likely within an interval [a,b].  
$$
f(x) = \frac{1}{b-a}, \quad a \le x \le b
$$  
*Example:* Random number generator picking between 0 and 1.

**Why distributions matter:** They help us model real phenomena, compute probabilities, and form the basis for hypothesis testing and confidence intervals.



## 🔹 5. Central Limit Theorem (CLT)

The CLT explains why the Normal distribution is so common:

- Regardless of the population distribution, the **distribution of the sample mean** approaches Normal as sample size grows.  
- Mean of sample means: $\mu_{\bar{X}} = \mu$  
- Standard error: $\sigma_{\bar{X}} = \sigma / \sqrt{n}$  

*Example:*  
- Population: Titanic passenger ages.  
- Take 50-passenger samples repeatedly, compute each sample's average age.  
- Distribution of sample averages ≈ Normal, mean ≈ 29.7, standard error ≈ σ / √50.  

**Intuition:** Even if individual ages are not normally distributed, the averages across many samples behave predictably.



## ✅ Summary

- Probability quantifies uncertainty and is essential for decision-making.  
- Random variables allow numeric representation of outcomes.  
- **Discrete vs Continuous:** Countable vs uncountable outcomes; important when choosing distributions and computing probabilities.  
- Binomial, Poisson, and Normal are fundamental models.  
- Central Limit Theorem explains why sample averages can be treated as Normal.



## 🔹 6. External Resources

- **Probability & Random Variables Tutorial (Khan Academy):**  
  [https://www.khanacademy.org/math/statistics-probability/probability-library](https://www.khanacademy.org/math/statistics-probability/probability-library)

- **Discrete vs Continuous Variables (Statistics How To):**  
  [https://www.statisticshowto.com/probability-and-statistics/statistics-definitions/discrete-vs-continuous-variable/](https://www.statisticshowto.com/probability-and-statistics/statistics-definitions/discrete-vs-continuous-variable/)
