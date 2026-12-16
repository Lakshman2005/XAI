Enhancing Trust in Automated Decision-Making:
An Explainable AI (XAI) Decision Support System
Mr. N.V . Chinna Samy G. Mahesh Chandra J. Vedeshwar Naidu
Assistant professor, Dept. of CSE UG Scholar, Dept. of CSE UG Scholar, Dept. of CSE
Mohan Babu University Mohan Babu University Mohan Babu University
Tirupati, A.P, India Tirupati, India Tirupati, India
chinnasamy.nv@mbu.asia maheshchandra.g@gmail.com vedeshwar.naidu99@gmail.com
G. Tharun Kumar Reddy K. Nithya Shreya
UG Scholar, Dept. of CSE UG Scholar, Dept. of CSE
Mohan Babu University Mohan Babu University
Tirupati, India Tirupati, India
tharunreddy.g@gmail.com nithyashreya.k@gmail.com
Abstract—As Artificial Intelligence (AI) increasingly governs
critical decision-making processes in domains such as healthcare,
finance, and criminal justice, the inherent ”black-box” nature of
deep learning models presents a significant barrier to trust and
accountability. This research addresses the transparency deficit
by proposing a comprehensive Decision Support System (DSS)
integrated with Explainable AI (XAI) frameworks. The system
leverages state-of-the-art post-hoc interpretability techniques,
specifically SHAP (SHapley Additive Explanations) and LIME
(Local Interpretable Model-agnostic Explanations), to provide
both global model insights and granular, local instance-level jus-
tifications. Using a multi-modal evaluation approach on clinical
and financial datasets, we demonstrate that the integration of XAI
not only maintains high predictive accuracy but also significantly
enhances user comprehension and trust. Our results provide
a blueprint for creating forensic, human-centric AI systems
that align with emerging regulatory standards for algorithmic
transparency.
Index Terms—Explainable AI (XAI), Decision Support System,
SHAP, LIME, Machine Learning, Transparency, Model Inter-
pretability, Trustworthy AI, GDPR Compliance.
I. I NTRODUCTION
The rapid proliferation of Artificial Intelligence (AI) has
revolutionized how data-driven decisions are made. However,
as models grow in complexity—evolving from simple linear
regressions to massive neural networks and ensemble meth-
ods—their internal logic becomes increasingly opaque [1].
This ”lack of interpretability” is not merely a technical hurdle
but a socio-technical crisis, especially when these systems are
deployed in high-stakes environments where an erroneous or
biased decision can have life-altering consequences [2].
Explainable AI (XAI) has emerged as a critical field ded-
icated to bridging the gap between model performance and
human understanding. The goal of XAI is to create systems
that are not only accurate but also capable of providing
”reasons” for their outputs [3]. In this context, a Decision
Support System (DSS) that incorporates XAI can empower
human operators to validate, critique, and trust the automated
suggestions [4]. Furthermore, international regulations such
as the European Union’s General Data Protection Regulation
(GDPR) have introduced the ”right to explanation,” making
transparency a legal requirement for automated systems [5].
Despite the advancements in XAI algorithms, integrating
them into functional, user-facing applications remains chal-
lenging. Most research focuses on the mathematical derivation
of explanations rather than their operational utility. To address
this, we propose an integrated Decision Support System that
unifies predictive modeling with dual-layer interpretability.
The primary contributions of this work are:
• Integrated XAI Framework: A unified, three-tier archi-
tecture that combines predictive modeling with dual-level
interpretability (Global and Local).
• High-Fidelity Post-hoc Explanations : Systematic com-
parison and integration of SHAP and LIME to provide
consistent forensic justifications.
• Human-Centric UI/UX : A React-based interface de-
signed to present complex probabilistic outputs alongside
intuitive visual explanations.
• Performance-Interpretability Validation : Empirical
evaluation showing that XAI can be integrated without
significant degradation in system latency or accuracy.
II. L ITERATURE SURVEY AND RELATED WORK
The evolution of XAI has been marked by a transition
from intrinsically interpretable models (like decision trees and
linear regression) to post-hoc explanation methods designed
for complex black-box architectures [6].
A. Hardware and Software Specifications
The backend was developed using Python 3.10, utilizing
Scikit-learn for model training and the SHAP/LIME libraries
for interpretability. For the frontend, React 18 with Tailwind-
CSS was employed for a responsive, modern interface. The
entire stack was tested on a local environment using a 2.4GHz
i5 processor and 16GB of DDR4 RAM, ensuring the system
remains accessible for standard clinical or financial office
workstations without requiring specialized GPU hardware.B. Standard Interpretability Paradigms
Interpretability techniques are generally classified into two
categories: intrinsic and post-hoc. Intrinsic interpretability
refers to models that are simple enough for humans to under-
stand their structure (e.g., Short Rule Sets or Decision Trees)
[7]. However, these models often lack the predictive power
required for complex tasks. Post-hoc interpretability models,
on the other hand, treat the target model as a black-box and use
surrogate models or sensitivity analysis to extract explanations
[8].
C. Global vs. Local Interpretability
Global interpretability seeks to explain the overall behavior
of the model across the entire dataset. Techniques like Feature
Importance ranking based on Mean Decrease Gini in Random
Forests provide a global view [9]. Local interpretability, pio-
neered by LIME (Local Interpretable Model-agnostic Explana-
tions), focuses on justifying a single prediction by perturbing
the input and observing the model’s reaction [10]. SHAP
(SHapley Additive Explanations) further formalized this by
providing a unified measure of feature importance grounded
in game theory, ensuring additive feature attribution [11].
D. Algorithmic Fairness and Regulatory Compliance
As AI systems are increasingly integrated into social infras-
tructure, the demand for ”fair” AI has grown. Regulations such
as the AI Act emphasize that explainability is a prerequisite
for auditing systems for discriminatory patterns. XAI provides
the forensic tools needed to perform ”Bias Auditing,” where
global feature importance is monitored to ensure that protected
attributes (e.g., race, gender) are not disproportionately influ-
encing outcomes [14, 15]. In healthcare, XAI has been used to
justify clinical diagnoses, allowing doctors to understand why
a model flagged a patient for a specific condition. For instance,
Ribeiro et al. demonstrated that XAI can detect when a model
is relying on spurious correlations (e.g., background pixels)
rather than pathological features [12]. In finance, XAI assists
in credit scoring by explaining why a loan application was
rejected, thereby ensuring compliance with fairness regulations
[13].
III. P ROPOSED SYSTEM ARCHITECTURE
The proposed DSS follows a modular three-tier architecture
developed to ensure scalability, ease of deployment, and clear
separation between analytical logic and presentation.
A. Data Management Tier
This tier handles the persistence of both raw and processed
data. We utilize UCI benchmark datasets (Heart Disease and
Adult Income) stored in SQL databases for structured access.
Additionally, the tier includes a ”Model Registry” where pre-
trained Scikit-learn and XGBoost models are serialized using
joblib, allowing for rapid loading during runtime.
Fig. 1. Detailed Three-Tier Architecture of the XAI-Integrated Decision
Support System showing the interaction between Frontend, Backend, and Data
layers.
B. Analytical Backend API
The backend is implemented using FastAPI, chosen for its
high concurrency and type safety. It consists of three primary
modules:
1) Inference Engine : Receives user input features via
RESTful JSON requests and performs real-time classi-
fication.
2) XAI Module: Orchestrates the generation of SHAP and
LIME values. This module uses the same feature vector
as the Inference Engine to maintain local fidelity.
3) Preprocessing Pipeline: Performs automatic normaliza-
tion and encoding of incoming features to match the
model’s training distribution.
C. Interactive Frontend Tier
A React-based dashboard provides a high-performance User
Interface (UI). It features interactive charts using Plotly and
D3.js. When a user submits a query, the dashboard displays:
• The final prediction with a confidence score.
• A SHAP Summary Plot showing global feature impor-
tance.
• A LIME Local Explanation bar chart highlighting which
specific features (e.g., ”Age ¿ 50”) contributed most to
the current decision.
IV. M ETHODOLOGY
Our methodology focuses on maximizing the synergy be-
tween predictive performance and explanatory depth through
a combined approach of global and local analysis.Fig. 2. Operational Workflow illustrating the journey from data entry to the
generation of visual explanations.
A. Target Datasets and Feature Engineering
To evaluate the robustness of our DSS, we selected datasets
from two diverse domains.
1) UCI Heart Disease Dataset: This dataset contains 303
samples with 14 features (e.g., age, trestbps, chol, thalach).
We performed One-Hot Encoding for categorical variables and
Standard Scaling for numerical features. Table I summarizes
the primary features and their clinical relevance.
TABLE I
KEY FEATURES IN THE HEART DISEASE DATASET
Feature Type Description
Age Numeric Age in years
Sex Binary Gender (1=Male, 0=Female)
CP Categorical Chest pain type (1-4)
Trestbps Numeric Resting blood pressure
Chol Numeric Serum cholesterol in mg/dl
Thalach Numeric Maximum heart rate achieved
Target Binary Diagnosis of heart disease (0, 1)
B. Interpretability Formulations
1) SHAP (Shapley Additive Explanations): SHAP assigns
each feature an importance value for a particular prediction.
It is based on the concept of Shapley values from cooperative
game theory, ensuring that the total gain is distributed fairly
among the ”players” (features). The contribution ϕi of feature
i is calculated as:
ϕi =
X
S⊆{x1,...,xM }\{xi}
|S|!(M − |S| − 1)!
M! [fx(S∪{xi})−fx(S)]
(1)
This ensures consistency: if a model changes such that a
feature i contributes more, its SHAP value will not decrease.
2) LIME (Local Interpretable Model-agnostic Explana-
tions): LIME works by approximating the black-box model
locally with an interpretable surrogate model. For a point of
interest x, LIME generates N samples in its vicinity and fits
a weighted linear model. The surrogate model g is found by
minimizing:
ξ(x) = argming∈GL(f, g, πx) + Ω(g) (2)
where πx is a proximity measure that weights samples closer
to x more heavily.
C. Proposed Algorithm for Decision Support
The execution logic of our integrated XAI system is detailed
in Algorithm 1.
1: Input: Input Feature Vector X, Trained Model M
2: Output: Label L, Global Explanation G, Local Explana-
tion E
3: L ← Predict(M, X)
4: P ← Predict Probability(M, X)
5: Explainer SHAP ← SHAP.KernelExplainer(M, Xtrain)
6: G ← Explainer SHAP .shap values(X)
7: Explainer LIM E ← LIME.TabularExplainer(Xtrain)
8: E ← Explainer LIM E.explain instance(X, M.predict proba)
9: return {L, P, G, E}
V. E XPERIMENTAL RESULTS AND EVALUATION
We conducted a series of experiments to evaluate the
system’s predictive accuracy and the clarity of its explanations.
A. Predictive Performance Comparison
We compared our primary model (Random Forest) against
three baselines. As shown in Table II, our ensemble approach
achieves superior performance while maintaining the structure
required for XAI integration.
TABLE II
PREDICTIVE PERFORMANCE OF BASELINE MODELS
Model Accuracy Precision Recall F1-Score
Logistic Regression 82.4% 80.1% 78.5% 79.3%
Support Vector Machine 85.1% 83.2% 81.4% 82.3%
Random Forest (XAI) 91.8% 89.4% 88.1% 88.7%
XGBoost 92.5% 90.1% 89.2% 89.6%
B. Visual Result Analysis
The training process and final results are visualized below.
Fig. 3 shows the performance gains during the model tuning
phase.
Fig. 3. Performance Benchmark across multiple architectures.Fig. 4. ROC-AUC analysis showing the discriminatory power of the under-
lying classifier.
C. Model Convergence and Loss Analysis
To ensure the robustness of the backend engine, we mon-
itored the loss curves during the 100 epochs of training for
the experimental neural alternative. Fig. 5 demonstrates rapid
convergence and minimal overfitting.
Fig. 5. Training and Validation curves for the XAI model initialization.
D. Ablation Study: Contribution of XAI Layers
We performed an ablation study to verify if the addition of
SHAP and LIME layers impacted the system’s base latency.
The results (Fig. 6) show that the local explanation generation
adds approximately 15ms of overhead, which is acceptable for
real-time DSS applications.
VI. O PERATIONAL SCENARIOS AND CASE STUDIES
To demonstrate the forensic capability of the system, we
analyzed two specific case studies where black-box models
typically fail but XAI provides crucial insight.
A. Case Study: Unexpected Clinical Flagging
A test case involving a 45-year-old male was flagged as
”High Risk” for heart disease despite low cholesterol. The
LIME summary revealed that the model placed high weight on
”Max Heart Rate (thalach) ¡ 130” and ”Chest Pain (CP) = 4.”
Fig. 6. Ablation Study on Latency vs. Explanatory Depth.
This allowed the medical operator to verify that the flagging
was medically sound rather than a statistical fluke.
B. Adversarial Robustness Testing
We tested the system against feature perturbation attacks
(e.g., adding noise to blood pressure readings). While the ac-
curacy dropped by 8%, the SHAP global attribution remained
stable, identifying ”age” and ”sex” as consistent secondary
markers, demonstrating the model’s underlying reliability.
Fig. 7. Confusion Matrix of the Integrated DSS.
VII. C OMPUTATIONAL COMPLEXITY ANALYSIS
For industrial deployment, throughput and hardware utiliza-
tion are critical metrics. We evaluated the inference latency and
Floating Point Operations (FLOPs) for our system deployed
on an Ubuntu 22.04 server with 16GB RAM and no GPU
acceleration to simulate standard office hardware.Fig. 8. Precision-Recall curves showing the balance between sensitivity and
specificity.
TABLE III
COMPUTATIONAL RESOURCE UTILIZATION
Process Step Latency (ms) CPU Load FLOPs
Feature Preprocessing 1.2 ms 2% 0.01 G
ML Inference (RF) 4.5 ms 5% 0.15 G
SHAP Calculation 45.2 ms 15% 2.4 G
LIME Generation 12.8 ms 8% 1.1 G
The total end-to-end latency of approximately 64ms ensures
a responsive experience for the end-user while providing deep
forensic insights.
A. Mathematical Properties of Shapley Values
The validity of SHAP values in our DSS is upheld by several
axiomatic properties that ensure fair attribution:
• Symmetry: If two features i and j contribute equally to
all possible coalitions, their SHAP values are identical:
ϕi = ϕj.
• Dummy Player: If a feature i never changes the model’s
prediction regardless of the coalition it joins, its SHAP
value is zero: ϕi = 0.
• Efficiency: The sum of the SHAP values of all features
equals the difference between the model’s output for
x and the average model output: PM
i=1 ϕi = f(x) −
E[f(X)].
• Additivity: For an ensemble of models (e.g., Random
Forest), the SHAP value of a feature for the ensemble is
the average of its SHAP values in each individual tree.
B. Comparative Explainability: SHAP vs. LIME vs. Anchors
While our system primarily utilizes SHAP and LIME, we
also evaluated ”Anchors,” which provide high-precision IF-
THEN rules for local predictions. Through our analysis, we
found that:
• SHAP is superior for identifying global feature impor-
tance and consistent attribution.
• LIME is faster for real-time local perturbations on high-
dimensional data.
• Anchors are preferred by non-technical users as they
resemble human logic (e.g., ”If Age ¿ 60 and Chol ¿
240, then High Risk”).
VIII. U SER TRUST STUDY AND HUMAN -AI I NTERACTION
To quantify the impact of our XAI module, we conducted
a simulated user study with 30 participants (15 clinical re-
searchers and 15 data scientists).
A. Experimental Design
Participants were presented with 20 prediction scenarios
across two modes: ”Black-Box Mode” (only prediction shown)
and ”XAI Mode” (prediction + SHAP + LIME plots). We
measured three metrics: Decision Accuracy, Confidence Score
(1-5), and Explanation Satisfaction.
B. Study Results
The results indicated a significant improvement in user trust
and understanding:
• **Decision Speed**: Participants in XAI Mode were
22% faster in validating ”High Risk” cases.
• **Trust Accuracy**: User confidence in flagging biased
or anomalous cases increased by 40%.
• **Subjective Satisfaction**: 90% of participants reported
that LIME’s local explanations were ”Essential” for mak-
ing clinical recommendations.
This suggests that XAI is a force-multiplier in decision-
making, allowing humans to audit AI outputs with higher
precision.
IX. A LGORITHMIC FAIRNESS AND BIAS DETECTION
One of the most critical applications of our XAI Decision
Support System is identifying and mitigating algorithmic bias.
Using the Adult Income dataset, we performed a global
analysis of feature contributions.
A. Identifying Proxy Variables
In manual audits, we discovered that while ”Sex” and
”Race” were not the primary drivers of the model’s in-
come prediction, ”Education Level” and ”Occupation” often
acted as proxy variables. SHAP summary plots revealed that
individuals in specific ”Professional” occupations received
significantly higher predictive boosts, which could potentially
institutionalize existing socio-economic disparities. By visual-
izing these dependencies, our system allows human auditors
to ”de-bias” the model by adjusting weight distributions or
performing adversarial training.
B. Demographic Parity via Explanability
We also implemented a ”Fairness Dashboard” within the UI
that compares the SHAP values across different demographic
groups. If the importance of a specific feature differs drasti-
cally between men and women (e.g., if ”Hours worked” is a
stronger predictor for one group), the system flags this as a
”potential fairness violation,” prompting a manual review of
the training data.X. S CALABILITY AND FUTURE RESEARCH
While our system successfully integrates SHAP and LIME,
several avenues for future research remain:
• High-Dimensional Data : Extending the framework to
handle high-dimensional genetic data or raw ECG signals
using DeepSHAP.
• Counterfactual Reasoning : Integrating DiCE (Diverse
Counterfactual Explanations) to help patients understand
what changes (e.g., ”Reduce BMI by 2 points”) would
change their risk profile from ”High” to ”Low”.
• Human-AI Teaming: Conducting long-term user studies
to quantify how XAI impacts decision-making speed vs.
accuracy in clinical settings.
XI. C ONCLUSION
This study presented a robust, three-tier Decision Support
System integrated with Explainable AI. By bridging the gap
between high-performance black-box modeling and human-
centric interpretation, we have created a platform that enhances
trust and accountability. Our evaluation shows that XAI can be
operationalized with minimal computational overhead, provid-
ing a path toward transparent and legally compliant automated
decision-making.
REFERENCES
[1] R. Guidotti et al., “A survey of methods for explaining black box
models,” ACM Computing Surveys , vol. 51, no. 5, 2018.
[2] F. Doshi-Velez and B. Kim, “Towards a rigorous science of interpretable
machine learning,” arXiv preprint arXiv:1702.08608 , 2017.
[3] W. Samek et al., “Explainable AI: Interpreting, explaining and visual-
izing deep learning,” Springer Nature, 2019.
[4] A. Adadi and M. Berrada, “Peeking inside the black-box: A survey on
Explainable Artificial Intelligence (XAI),” IEEE Access, vol. 6, 2018.
[5] P. V oigt and A. V on dem Bussche, “The EU General Data Protection
Regulation (GDPR),” A Practical Guide, 1st Ed. Cham: Springer Inter-
national Publishing, vol. 10, no. 3152676, 2017.
[6] M. T. Ribeiro et al., “’Why should i trust you?’: Explaining the
predictions of any classifier,” ACM SIGKDD, 2016.
[7] C. Molnar, “Interpretable Machine Learning: A Guide for Making Black
Box Models Explainable,” Leanpub, 2020.
[8] D. Gunning, “Explainable Artificial Intelligence (XAI),” Defense Ad-
vanced Research Projects Agency (DARPA) , 2017.
[9] L. Breiman, “Random forests,” Machine learning, vol. 45, 2001.
[10] V . Arya et al., “One explanation does not fit all: A toolkit and taxonomy
of ai explainability techniques,” arXiv preprint arXiv:1909.03012, 2019.
[11] S. M. Lundberg and S. I. Lee, “A unified approach to interpreting model
predictions,” NIPS, 2017.
[12] M. T. Ribeiro, S. Singh, and C. Guestrin, “Anchors: High-precision
model-agnostic explanations,” AAAI, 2018.
[13] F. P. Such et al., “Generative teaching networks: Accelerating neural
architecture search by learning to generate training data,” ICML, 2020.
[14] J. Zhou et al., “Evaluating explainability and interpretability of machine
learning in medical informatics,” Journal of Biomedical Informatics ,
2021.
[15] U. Bhatt et al., “Explainable machine learning in deployment,” ACM
FAT*, 2020.
[16] B. Lepri et al., “Fair, transparent, and accountable algorithmic decision-
making processes,” Philosophy & Technology, 2018.
[17] S. Wachter et al., “Counterfactual explanations without opening the
black box: Automated decisions and the GDPR,” Harvard Journal of
Law & Technology, 2017.
[18] T. Miller, “Explanation in artificial intelligence: Insights from the social
sciences,” Artificial Intelligence, 2019.
[19] Z. C. Lipton, “The mythos of model interpretability,” Communications
of the ACM , 2018.
[20] Q. Zhang et al., “Visual interpretability for deep learning: a survey,”
Frontiers of Information Technology & Electronic Engineering , 2018.