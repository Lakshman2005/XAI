import re

with open('chapters/testing.tex', 'r', encoding='utf-8') as f:
    content = f.read()

def extract_section(content, section_name):
    pattern = r'\\section\{' + re.escape(section_name) + r'\}(.*?)(?=\\section\{|\\chapter\{|$)'
    match = re.search(pattern, content, re.DOTALL)
    return match.group(1).strip() if match else ""

intro = extract_section(content, 'Overview of XAI System Validation methodologies')
rtm = extract_section(content, 'Requirements Traceability Matrix (RTM)')
unit = extract_section(content, 'Functional and Unit Testing Protocols')
scenario = extract_section(content, 'Operation Scenario Verification')
robust = extract_section(content, 'Adversarial Robustness Simulation Testing')
integ = extract_section(content, 'System Output Integrity Checking')
ux = extract_section(content, 'Usability and User Experience (UX) Evaluation')

new_content = r"\chapter{EXECUTION PROCEDURE AND TESTING}" + "\n\n"

# 5.1 Introduction
new_content += r"\section{Introduction}" + "\n"
new_content += intro + "\n\n"

# 5.2 Execution Procedure
new_content += r"\section{Execution Procedure}" + "\n"
new_content += r"""
The execution procedure delineates the exact sequence of operations required to deploy and utilize the system:
\begin{enumerate}
    \item \textbf{Environment Setup:} Ensure Python 3.10+ and Node.js are installed.
    \item \textbf{Backend Initialization:} Navigate to the backend directory, install requirements via \texttt{pip install -r requirements.txt}, and launch the FastAPI server using \texttt{uvicorn main:app --reload}.
    \item \textbf{Frontend Initialization:} Navigate to the frontend directory, install dependencies via \texttt{npm install}, and start the React development server using \texttt{npm run dev}.
    \item \textbf{System Access:} Access the dashboard via the designated local host port (e.g., \texttt{localhost:3000}).
    \item \textbf{Inference Execution:} Input structured data through the UI forms and trigger the model inference to view the generated predictive and explanatory results.
\end{enumerate}
""" + "\n\n"

# 5.3 Test Cases
new_content += r"\section{Test Cases}" + "\n"
new_content += r"\subsection{Operation Scenario Verification}" + "\n" + scenario + "\n\n"
new_content += r"\subsection{Adversarial Robustness Simulation Testing}" + "\n" + robust + "\n\n"

# 5.4 Testing Methods
new_content += r"\section{Testing Methods}" + "\n"
new_content += r"\subsection{Functional and Unit Testing Protocols}" + "\n" + unit + "\n\n"
new_content += r"\subsection{System Output Integrity Checking}" + "\n" + integ + "\n\n"

# 5.5 Testing Results
new_content += r"\section{Testing Results}" + "\n"
new_content += r"\subsection{Requirements Traceability Matrix (RTM)}" + "\n" + rtm + "\n\n"
new_content += r"\subsection{Usability and User Experience (UX) Evaluation}" + "\n" + ux + "\n\n"

with open('chapters/testing.tex', 'w', encoding='utf-8') as f:
    f.write(new_content)

