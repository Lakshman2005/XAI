import re

with open('chapters/literature_survey.tex', 'r') as f:
    content = f.read()

# 1. Introduction
content = content.replace(r'\section{Evolution of Model Interpretability}', r'\section{Introduction}')

# 2. Literature Review
# We replace the first section of the lit review to introduce the main section
content = content.replace(r'\section{Standard Interpretability Paradigms: Intrinsic vs. Post-Hoc}', r'\section{Literature Review}' + '\n' + r'\subsection{Standard Interpretability Paradigms: Intrinsic vs. Post-Hoc}')

# For the rest, we downgrade section to subsection, and subsection to subsubsection
# We need to be careful not to downgrade 'Introduction' and 'Literature Review'
# So we specifically replace known headings

replacements = {
    r'\section{Resolution Scales: Global vs. Local Explanations}': r'\subsection{Resolution Scales: Global vs. Local Explanations}',
    r'\section{Algorithmic Fairness and Regulatory Compliance Frameworks}': r'\subsection{Algorithmic Fairness and Regulatory Compliance Frameworks}',
    r'\section{Comparative Analysis of Recent XAI Implementations (2020--2024)}': r'\subsection{Comparative Analysis of Recent XAI Implementations (2020--2024)}',
    r'\section{Advanced XAI Paradigms and Emergent Methodologies}': r'\subsection{Advanced XAI Paradigms and Emergent Methodologies}',
    r'\subsection{Counterfactual Explanations and "What-If" Analysis}': r'\subsubsection{Counterfactual Explanations and "What-If" Analysis}',
    r'\subsection{Visual Explanations: Saliency and Gradient Mapping}': r'\subsubsection{Visual Explanations: Saliency and Gradient Mapping}',
    r'\subsection{Algorithmic Fairness and Bias Detection}': r'\subsubsection{Algorithmic Fairness and Bias Detection}',
    r'\section{Human-Centric Explainable AI (HCXAI)}': r'\subsection{Human-Centric Explainable AI (HCXAI)}',
    r'\subsection{Explanation Stability and Robustness}': r'\subsubsection{Explanation Stability and Robustness}',
    r'\subsection{Regulatory Compliance Frameworks (GDPR vs. EU AI Act)}': r'\subsubsection{Regulatory Compliance Frameworks (GDPR vs. EU AI Act)}',
    r'\section{Synthesis and Identified Research Gaps}': r'\section{Research Gap}'
}

for old, new in replacements.items():
    content = content.replace(old, new)

# Add Motivation and Conclusion at the end
additions = r'''
% -------------------------------------------------------------
\section{Motivation for Proposed System}
% -------------------------------------------------------------
The rapid expansion of AI in critical domains demands a seamless integration of robust predictive power with transparent, human-understandable explanations. Current frameworks often isolate the black-box model from the explainer, leading to inefficiencies and a lack of real-time responsiveness. This project is motivated by the critical need to build a unified, high-performance Explainable AI (XAI) Decision Support System. By engineering an architecture that natively embeds both global auditing capabilities (via SHAP) and local, instance-level justifications (via LIME), this system aims to bridge the transparency gap, thereby fostering trust among domain experts and ensuring compliance with stringent regulatory frameworks.

% -------------------------------------------------------------
\section{Conclusion}
% -------------------------------------------------------------
In summary, the transition from inherently transparent statistical models to opaque deep learning and ensemble architectures has necessitated the development of advanced post-hoc interpretability techniques. While SHAP and LIME provide solid mathematical foundations for feature attribution, there remains a pressing need for integrated, full-stack systems that can deploy these algorithms in real-time, user-facing environments. Addressing this gap is the primary focus of the proposed XAI Decision Support System, which strives to make complex automated decisions accessible, fair, and trustworthy.
'''

if r'\section{Motivation for Proposed System}' not in content:
    content += additions

with open('chapters/literature_survey.tex', 'w') as f:
    f.write(content)
