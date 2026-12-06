---
type: summary
---

# A Neural Network Model for Team Viability

**Citation:** Dimas, I. D., Rocha, H., Rebelo, T., & Lourenço, P. R. (2017). A Neural Network Model for Team Viability. In *Computational Science and Its Applications — ICCSA 2017*, Lecture Notes in Computer Science.

**Research question / purpose:** Do [[Team_Psychological_Capital|team psychological capital]] and [[Team_Learning|team learning]] relate to [[Team_Viability|team viability]] *linearly*, or do standard linear models mask a nonlinear (curvilinear) relationship that a radial-basis-function neural network can reveal?

**Theoretical framework:** Hackman's three-dimensional team effectiveness model, with team viability (the team's capacity to adapt and keep working together) as the criterion; team psychological capital (self-efficacy, hope, optimism, resilience, aggregated to team level) and Edmondson's (1999) team learning behaviors (seeking feedback, exploring, experimenting, reflecting, discussing errors) as the two predictors.

**Method:** Cross-sectional survey of 82 Portuguese work teams (353 members + 82 leaders, 57 organizations). Members rated team psychological capital; leaders rated team learning and team viability (different raters per construct, reducing common-method bias). Three model types fit and compared on held-out test data: multiple linear regression, Thin Plate RBF regression, and an RBF-based feed-forward neural network (2 inputs, 10 hidden neurons, 1 output). 

**Key findings:**
- Both predictors correlate positively with team viability (psychological capital r = .50, learning r = .59), justifying their inclusion — but the *shape* of the relationship is the paper's real point.
- On held-out test data, the neural network model outperformed both the linear model and the Thin Plate RBF model (R² = .47 vs. .39 vs. .31 respectively).
- The relationship is **curvilinear, not linear**: viability rises with increasing psychological capital and team learning only up to a threshold, then *declines* at the highest levels of either predictor — a linear model cannot capture this and would wrongly imply "more is always better."
- Interpretation: too much team learning may crowd out results-focused effort (echoing Bunderson & Sutcliffe, 2003), and too much team psychological capital may tip into overconfidence, more errors, and reduced viability.

**Key figures:**

![Figure 4: Three-dimensional surface of linear, thin plate RBF and RBF neural network models](assets/2026-07-14j_NN_Team_Viability_Dimas2017_P332_fig4.png)
*Figure 4 — response surfaces for all three models over (team learning × psychological capital) → viability. The linear surface is a flat plane; the neural-network surface visibly rises then falls, showing the threshold-and-decline pattern the linear model misses.*

**Limitations:** Cross-sectional design — no causal claims about the direction of the psychological-capital/learning → viability relationship; single-country (Portugal) sample; small N (82 teams) for a neural-network approach, which typically benefits from larger data sets; RBF interpolation models are exact-fit by construction, so their apparent "extra" nonlinearity between data points needed independent test-set validation (which the paper did perform) to be trusted rather than dismissed as overfitting noise.

**Relevance to my research:**

**Feeds into:** [[Team_Viability|Team Viability]], [[Team_Psychological_Capital|Team Psychological Capital]], [[Team_Learning|Team Learning]], [[Team_Effectiveness|Team Effectiveness]]
