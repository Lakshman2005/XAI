import re

with open('chapters/results.tex', 'r', encoding='utf-8') as f:
    res_content = f.read()

with open('chapters/benchmarking.tex', 'r', encoding='utf-8') as f:
    bm_content = f.read()

def extract_section(content, section_name):
    pattern = r'\\section\{' + re.escape(section_name) + r'\}(.*?)(?=\\section\{|\\chapter\{|$)'
    match = re.search(pattern, content, re.DOTALL)
    return match.group(1).strip() if match else ""

eda = extract_section(res_content, 'Exploratory Data Analysis (EDA) and Feature Distributions')
pred_perf = extract_section(res_content, 'Predictive Performance Comparison Across Domains')
comp_comp = extract_section(res_content, 'Computational Complexity and Resource Utilization Matrix')
cases = extract_section(res_content, 'Forensic Case Studies and Diagnostic Deep Dives')

# Notice there are two "Global Interpretability and Feature Dominance Analysis" in the output
# I will just grab the first one or split it manually using regex for all text from the first one
pattern_global = r'\\section\{Global Interpretability and Feature Dominance Analysis\}(.*)'
match_global = re.search(pattern_global, res_content, re.DOTALL)
global_interp = match_global.group(1).strip() if match_global else ""

bm_latency = extract_section(bm_content, 'Computational Complexity and Execution Latency')
bm_fidelity = extract_section(bm_content, 'Fidelity and Stability Benchmarks')
bm_tradeoff = extract_section(bm_content, 'The Accuracy-Interpretability Trade-off Curve')

new_content = r"\chapter{RESULTS \& PERFORMANCE EVALUATION}" + "\n\n"

# 6.1 Introduction
new_content += r"\section{Introduction}" + "\n"
new_content += "This chapter presents the empirical results of the proposed XAI Decision Support System.\n\n"
new_content += r"\subsection{Exploratory Data Analysis (EDA) and Feature Distributions}" + "\n" + eda + "\n\n"

# 6.2 System Outputs Explanation
new_content += r"\section{System Outputs Explanation}" + "\n"
new_content += r"\subsection{Forensic Case Studies and Diagnostic Deep Dives}" + "\n" + cases + "\n\n"

# 6.3 Performance Evaluation
new_content += r"\section{Performance Evaluation}" + "\n"
new_content += r"\subsection{Predictive Performance Comparison Across Domains}" + "\n" + pred_perf + "\n\n"
new_content += r"\subsection{Execution Latency and Resource Utilization}" + "\n" + bm_latency + "\n\n" + comp_comp + "\n\n"
new_content += r"\subsection{Fidelity and Stability Benchmarks}" + "\n" + bm_fidelity + "\n\n"
new_content += r"\subsection{The Accuracy-Interpretability Trade-off Curve}" + "\n" + bm_tradeoff + "\n\n"

# 6.4 Discussion of Results
new_content += r"\section{Discussion of Results}" + "\n"
new_content += r"\subsection{Global Interpretability and Feature Dominance Analysis}" + "\n" + global_interp + "\n\n"

with open('chapters/results.tex', 'w', encoding='utf-8') as f:
    f.write(new_content)

