# Correlation, Causality, and Covariance

This guide explains the differences between **correlation**, **causality**, and **covariance**, which are fundamental concepts in statistics and data analysis.

# 1. Covariance

Covariance measures how two variables **change together**.  

- Positive covariance → variables tend to increase or decrease together.  
- Negative covariance → one variable increases when the other decreases.  
- Zero covariance → no linear relationship (but does not imply independence).

**Formula:**  

$$
\text{Cov}(X,Y) = \frac{\sum_{i=1}^{n} (X_i - \bar{X})(Y_i - \bar{Y})}{n}
$$

**Example:**  
- Heights and weights of people: as height increases, weight tends to increase → positive covariance.  
- Temperature and heating bills: as temperature decreases, heating bills increase → negative covariance.

**Intuition:**  
- Covariance tells you **direction of relationship** but not the **strength in standardized terms**.  
- Its units depend on the units of X and Y, making interpretation less straightforward.

# 2. Correlation

Correlation is a **standardized version of covariance** that measures both **strength and direction** of a linear relationship.

- Values range from **-1 to +1**.  
  - **+1** → perfect positive linear relationship  
  - **-1** → perfect negative linear relationship  
  - **0** → no linear relationship  

**Formula (Pearson correlation):**  

$$
r = \frac{\text{Cov}(X,Y)}{\sigma_X \sigma_Y} = \frac{\sum (X_i - \bar{X})(Y_i - \bar{Y})}{\sqrt{\sum (X_i - \bar{X})^2 \sum (Y_i - \bar{Y})^2}}
$$

**Example:**  
- Study hours vs. exam scores, r = 0.85 → strong positive.  
- Ice cream sales vs. temperature, r = 0.90 → strong positive.

**Intuition:**  
- Correlation is **dimensionless**, so easier to interpret than covariance.  
- **Does not imply causation** — correlation only describes a relationship.

# 3. Causality

Causality refers to a **cause-and-effect relationship**: changes in one variable **directly produce changes** in another.

- Requires careful experimental design, not just observational data.  
- Often established using **controlled experiments**, **randomization**, or advanced techniques like **instrumental variables** or **causal inference models**.

**Intuition:**  
- Correlation may exist without causation (spurious correlation).  
- Example of causation: Pressing the accelerator causes the car to speed up.  
- Example of correlation without causation: Ice cream sales and drowning deaths both increase in summer — no causal link.

**Key Points:**  
- **Correlation measures association**; **causality proves influence**.  
- Inferring causality from correlation alone is **dangerous**.

# 4. Comparison Table

| Concept      | Measures                  | Example                                    | Key Takeaway |
|-------------|---------------------------|--------------------------------------------|-------------|
| Covariance  | Direction of co-movement | Heights and weights → positive covariance | Indicates direction but not standardized strength |
| Correlation | Strength & direction     | Study hours vs. exam scores → r=0.85 | Dimensionless, easier to interpret, still does not imply causation |
| Causality   | Cause-effect relationship | Pressing accelerator → car speeds up | Requires proper experimental or causal inference design; correlation alone is insufficient |


# 5. Key Intuitions

1. **Covariance** → tells direction, but magnitude is hard to interpret.  
2. **Correlation** → standardized covariance; easy to compare across datasets, but still **no causality**.  
3. **Causality** → proves one variable directly influences another; requires **experiments** or **strong assumptions**.  

**Warning:**  
- Always be cautious interpreting correlations as causation.  
- Use controlled experiments, domain knowledge, or causal inference methods to establish true causal relationships.
