Enhancing Trust in Automated Decision-Making:
An Explainable AI (XAI) Decision Support System
Mr.N.V .Chinna Samy G.Mahesh Chandra J.Vedeshwar Naidu
Asst. Prof., Dept. of CSE UG Scholar, Dept. of CSE UG Scholar, Dept. of CSE
Mohan Babu University Mohan Babu University Mohan Babu University
Tirupati, AP, India Tirupati, AP, India Tirupati, AP, India
chinnasamy300578@gmail.com gmaheshchandra75@gmail.com jupallivedeshwar@gmail.com
G.Tharun Kumar Reddy K. Nithya Shreya
UG Scholar, Dept. of CSE UG Scholar, Dept. of CSE
Mohan Babu University Mohan Babu University
Tirupati, AP, India Tirupati, AP, India
gthatunkumarreddy@gmail.com nithyashreyakottedi@gmail.com
Abstract —The adoption of Artificial Intelligence (AI) in critical
domains has amplified the need for transparency. Traditional
”black box” models limit trust and compliance. This work
presents an Explainable AI (XAI) Decision Support System,
an interactive web platform delivering accurate predictions
with human-understandable explanations. Integrating SHAP and
LIME, it provides global and local interpretability. The system
features a modular architecture with a React frontend and
Python backend, enabling users to visualize decision reasoning.
This solution demonstrates effective XAI deployment to bridge
the gap between complex models and user understanding.
Index Terms —Explainable AI (XAI), Machine Learning, Deci-
sion Support Systems, SHAP, LIME, transparency, interpretabil-
ity, web-based platform.
I. I NTRODUCTION
A. Motivation
Artificial Intelligence (AI) has rapidly transformed various
industries, enabling automated decision-making in critical ar-
eas such as medical diagnosis, credit scoring, autonomous
driving, and criminal justice. The promise of AI lies in its
ability to process vast amounts of data and identify patterns
that are imperceptible to humans. Deep learning models, in
particular, have achieved unprecedented accuracy in tasks
ranging from image recognition to natural language process-
ing. However, this performance often comes at the cost of
interpretability. Complex models like Deep Neural Networks
(DNNs) and Ensemble methods (e.g., Random Forests, Gradi-
ent Boosting Machines) operate as ”black boxes,” where the
internal logic mapping inputs to outputs is opaque.
This lack of transparency creates a significant barrier to
adoption in high-stakes domains. When a model predicts
a high probability of heart disease or denies a loan ap-
plication, stakeholders—whether they are doctors, patients,
or loan officers—need to understand the ”why” behind the
decision. Without this understanding, trust in the system
erodes. Furthermore, opaque models can inadvertently learn
and propagate biases present in the training data, leading to
unfair or discriminatory outcomes. Therefore, bridging the gapbetween model accuracy and interpretability is not merely a
technical challenge but a societal imperative.
B. Problem Statement
Despite the advancements in AI, a critical dichotomy exists:
the most accurate models are often the least interpretable,
while the most interpretable models (like Linear Regression
or Decision Trees) often lack the predictive power required
for complex real-world problems. Existing solutions often
prioritize accuracy over interpretability, making it difficult for
stakeholders to validate model behavior, identify biases, or
comply with regulations.
The legal landscape is also shifting. Regulations such as
the European Union’s General Data Protection Regulation
(GDPR) imply a ”right to explanation,” mandating that au-
tomated decisions significantly affecting individuals must be
explainable. Similarly, the proposed EU AI Act categorizes
high-risk AI systems (e.g., in employment, credit, healthcare)
as requiring transparency and human oversight. Consequently,
there is a pressing need for a comprehensive, user-friendly
platform that not only provides accurate predictions but also
demystifies the decision-making process for non-technical
users, ensuring compliance and fostering trust.
Fig. 1. The Trade-off between accuracy and interpretability.
The trade-off illustrated in Fig. 1 highlights the core chal-
lenge: balancing the complexity required for high performancewith the simplicity needed for understanding. This project
addresses this by integrating post-hoc explainability methods
into a unified, interactive web interface.
C. Objectives of the Study
The primary objective of this study is to develop an inter-
active Explainable AI Decision Support System that democ-
ratizes access to XAI tools. Specific goals include:
•Designing a modular three-tier architecture that seam-
lessly integrates robust machine learning models with
state-of-the-art XAI techniques.
•Implementing and optimizing SHAP (SHapley Additive
Explanations) and LIME (Local Interpretable Model-
Agnostic Explanations) algorithms to provide both global
(dataset-level) and local (instance-level) explanations.
•Developing a user-friendly, responsive web interface that
allows users to upload datasets, train models, and visual-
ize explanations without writing code.
•Comparing the efficacy and computational efficiency of
different explanation methods within a real-time web
environment.
D. Contribution Overview
This work focuses on the practical implementation and
deployment of XAI techniques. The key contributions include:
1) A unified framework combining predictive modeling
with a suite of interpretability tools, accessible via a
web browser.
2) A comparative analysis of SHAP and LIME, highlight-
ing their respective strengths and weaknesses in the
context of user trust and computational overhead.
3) An intuitive dashboard design that visualizes feature
importance, dependence plots, and decision boundaries,
making complex AI decisions accessible to laypersons
and domain experts alike.
4) Demonstration of the system’s utility in a medical diag-
nosis scenario, showing how XAI can aid clinicians in
validating model predictions against medical knowledge.
Fig. 2. Conceptual overview of the Explainable AI (XAI) process.
Fig. 2 provides a conceptual overview of the system’s
workflow, where the XAI module acts as an intermediary to
clarify the ”why” behind specific predictions.II. B ACKGROUND AND FUNDAMENTALS
A. System Overview
The system developed in this study is a web-based appli-
cation built using a modern technology stack. It serves as a
bridge between complex data analysis and decision-makers.
Users interacts with the system through a frontend interface,
while the backend handles data processing, model inference,
and explanation generation.
B. Core Concepts
1) Explainable AI (XAI): XAI refers to a set of processes
and methods that allow human users to comprehend and trust
the results and output created by machine learning algorithms.
It is essential for verifying that the model works as intended
and for understanding the rationale behind specific decisions.
2) SHAP (SHapley Additive Explanations): SHAP is a
game-theoretic approach to explain the output of any machine
learning model. It connects optimal credit allocation with
local explanations using the classic Shapley values from game
theory.
3) LIME (Local Interpretable Model-Agnostic Explana-
tions): LIME explains the predictions of any classifier in an
interpretable and faithful manner, by learning an interpretable
model locally around the prediction.
C. Technology Overview
The backend is powered by Python, utilizing libraries such
as Scikit-learn for machine learning, and SHAP and LIME
for explainability. The web framework (e.g., FastAPI or Flask)
serves the API endpoints. The frontend is built using React to
ensure a responsive and interactive user experience.
D. Technology Overview
The backend uses Python (Scikit-learn, SHAP, LIME) for
ML and explanations. The frontend is built with React for
an interactive UX. The system operates in standard web
environments.
III. R ELATED WORK
A. Existing Approaches
Several approaches have been proposed to address the
black-box nature of AI. Early methods focused on using in-
trinsically interpretable models like Decision Trees and Linear
Regression [1]. However, these often fall short in accuracy
compared to complex ensembles or neural networks. Subse-
quent research introduced post-hoc interpretability techniques.
Ribeiro et al. introduced LIME [2], which approximates com-
plex models locally with linear explanations. Lundberg and
Lee proposed SHAP [3], unifying several existing methods to
provide consistent feature attribution.
Further studies have explored the visualization of these
explanations. Dashboard-based approaches [4]-[6] have been
developed to present model performance and fairness metrics.
In the medical domain, XAI has been used to explain diagnos-
tic models [7]-[9], enhancing clinician trust. In finance, similar
techniques are applied to credit risk assessment [10].B. Limitations of Existing Systems
Despite these advancements, many existing tools are either
standalone libraries requiring coding expertise or specialized
tools limited to specific domains. There is a lack of integrated,
general-purpose platforms that allow non-technical users to
easily upload data and obtain explanations without writing
code. Furthermore, current web-based XAI tools often suffer
from latency issues or lack interactive visualization capabilities
[11]-[15].
C. Comparative Observations
Table I summarizes the limitations of existing methods
compared to the approach implemented in this study. While
tools like ’InterpretML’ provide excellent backend capabilities,
they often lack a user-friendly frontend. Our system integrates
these powerful backends into an accessible web interface.
TABLE I
COMPARISON WITH EXISTING XAI A PPROACHES
Features Traditional ML Standalone XAI Libs Our System
Accuracy High High High
Interpretability Low High High
Usability Low Low (Code-heavy) High (GUI)
Integration Manual Manual Automated
Visualization Basic Static Plots Interactive
IV. S YSTEM ARCHITECTURE AND DESIGN
A. Overall Architecture
The design integrates a three-tier architecture: the Presenta-
tion Layer (Frontend), the Application Layer (Backend), and
the Data Layer. The Presentation Layer handles user interac-
tions and visualizations. The Application Layer contains the
logic for data preprocessing, model training, and explanation
generation. The Data Layer manages the datasets and stored
models.
Fig. 3. System Architecture Diagram.
B. Component Description
•User Interface : Built with React, providing a clean
dashboard for data input and results viewing.
•ML Engine : Utilizes Scikit-learn to train models like
Random Forest and Gradient Boosting.
•XAI Module : specific wrappers for SHAP and LIME
computations.
•API Gateway : Manages communication between fron-
tend and backend via RESTful endpoints.C. Data Flow Description
1. **Input**: User selects a dataset (CSV format) and target
variable. 2. **Processing**: The backend cleans the data,
handles missing values, and encodes categorical features. 3.
**Training**: The selected model is trained on the processed
data. 4. **Explanation**: For a selected prediction, the XAI
module computes feature importance scores (SHAP values)
or local surrogates (LIME). 5. **Output**: JSON response
containing prediction and explanation data is sent to the
frontend for rendering graphs.
D. Module Interaction
The modules interact primarily through asynchronous API
calls. When a user requests a prediction explanation, the
frontend sends the instance data to the ‘/explain‘ endpoint. The
backend invokes the model for prediction and then the SHAP
explainer. The results are aggregated and returned, minimizing
latency by caching explainer objects where possible.
V. M ETHODOLOGY
A. Data Collection Process
The system is designed to be dataset-agnostic, capable of
handling any structured tabular data (CSV format) where
the target variable is categorical (classification) or continuous
(regression). For validation and demonstration purposes in this
study, we utilized standard benchmark datasets:
1)UCI Heart Disease Dataset : Used for binary classifica-
tion (Presence vs. Absence of disease). It consists of 303
instances with 13 features including age, sex, chest pain
type (cp), resting blood pressure (trestbps), and serum
cholesterol (chol).
2)UCI Adult Income Dataset : Used to predict if income
exceeds $50K/yr based on census data. This tests the
system’s handling of categorical variables and larger
data volumes.
B. Feature Processing
Data preprocessing is a critical step to ensure model per-
formance. An automated pipeline within the backend handles
the following steps:
1)Missing Value Imputation : For numerical features,
missing values are imputed using the median strategy
to be robust against outliers. For categorical features,
the mode (most frequent value) is used.
2)Categorical Encoding : Machine learning models re-
quire numerical input. We employ One-Hot Encoding for
nominal variables (e.g., ’Gender’, ’Chest Pain Type’) to
avoid introducing ordinal relationships where none exist.
Label Encoding is used for the target variable.
3)Feature Scaling : To ensure uniform contribution to
the model (especially for distance-based calculations in
LIME), numerical features are standardized using Z-
score normalization:
z=x−µ
σ(1)