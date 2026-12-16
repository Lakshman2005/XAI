import re

with open('chapters/analysis_design.tex', 'r', encoding='utf-8') as f:
    ad_content = f.read()

with open('chapters/methodology_deepdive.tex', 'r', encoding='utf-8') as f:
    md_content = f.read()

def extract_section(content, section_name):
    # Regex to capture everything from \section{...} until the next \section or \chapter or end of file
    pattern = r'\\section\{' + re.escape(section_name) + r'\}(.*?)(?=\\section\{|\\chapter\{|$)'
    match = re.search(pattern, content, re.DOTALL)
    return match.group(1).strip() if match else ""

# Analysis Design parts
intro_arch = extract_section(ad_content, 'Introduction to System Architecture')
three_tier = extract_section(ad_content, 'Detailed Three-Tier Architectural Framework')
data_eng = extract_section(ad_content, 'Dataset Engineering and Normalization')
math_pred = extract_section(ad_content, 'Mathematical Foundations of Predictive Modeling')
math_interp = extract_section(ad_content, 'Mathematics of Interpretability Formulations')
uml_rep = extract_section(ad_content, 'Unified UML System Representation')

# Methodology parts
perm_feat = extract_section(md_content, 'Permutation-Based Feature Importance Optimization')
loss_func = extract_section(md_content, 'Loss Functions and Surrogate Fidelity')
num_stab = extract_section(md_content, 'Numerical Stability and Floating-Point Precision')
algo_form = extract_section(md_content, 'Algorithmic Formalization of the DSS Workflow')

# Construct new content
new_content = r"\chapter{ANALYSIS \& DESIGN}" + "\n\n"

# 3.1 Introduction
new_content += r"\section{Introduction}" + "\n" + intro_arch + "\n\n"

# 3.2 System Analysis
new_content += r"\section{System Analysis}" + "\n"
new_content += "System analysis involves a rigorous understanding of the underlying mathematical models, dataset requirements, and performance boundaries needed to implement an effective XAI decision support system.\n\n"
new_content += r"\subsection{Mathematical Foundations of Predictive Modeling}" + "\n" + math_pred + "\n\n"
new_content += r"\subsection{Mathematics of Interpretability Formulations}" + "\n" + math_interp + "\n\n"
new_content += r"\subsection{Permutation-Based Feature Importance Optimization}" + "\n" + perm_feat + "\n\n"
new_content += r"\subsection{Loss Functions and Surrogate Fidelity}" + "\n" + loss_func + "\n\n"
new_content += r"\subsection{Numerical Stability and Floating-Point Precision}" + "\n" + num_stab + "\n\n"

# 3.3 System Requirements
new_content += r"\section{System Requirements}" + "\n"
new_content += r"""
To ensure the proposed Explainable AI Decision Support System functions efficiently in a production environment, the following system requirements are defined:

\textbf{Hardware Requirements:}
\begin{itemize}
    \item \textbf{Processor:} Multi-core CPU (e.g., Intel Core i5/i7 or AMD Ryzen equivalent) for parallel processing of Shapley value permutations.
    \item \textbf{RAM:} Minimum 8GB (16GB recommended) to hold deserialized machine learning models and handle high-throughput memory operations during inference.
    \item \textbf{Storage:} Minimum 50GB SSD for high-speed dataset retrieval and storage of model artifacts.
\end{itemize}

\textbf{Software Requirements:}
\begin{itemize}
    \item \textbf{Operating System:} Windows 10/11, macOS, or Linux-based distribution (Ubuntu 20.04+ recommended for deployment).
    \item \textbf{Backend Framework:} Python 3.10+, FastAPI for asynchronous RESTful API delivery.
    \item \textbf{Machine Learning Libraries:} Scikit-learn, SHAP, LIME, Pandas, NumPy.
    \item \textbf{Frontend Framework:} Node.js (v16+), React 18, TailwindCSS for user interface rendering.
\end{itemize}
""" + "\n\n"

# 3.4 System Design
new_content += r"\section{System Design}" + "\n"
new_content += r"\subsection{Dataset Engineering and Normalization}" + "\n" + data_eng + "\n\n"
new_content += r"\subsection{Detailed Three-Tier Architectural Framework}" + "\n" + three_tier + "\n\n"
new_content += r"\subsection{Unified UML System Representation}" + "\n" + uml_rep + "\n\n"
new_content += r"\subsection{Algorithmic Formalization of the DSS Workflow}" + "\n" + algo_form + "\n\n"

with open('chapters/analysis_design.tex', 'w', encoding='utf-8') as f:
    f.write(new_content)

