import re

with open('chapters/implementation.tex', 'r', encoding='utf-8') as f:
    content = f.read()

def extract_section(content, section_name):
    pattern = r'\\section\{' + re.escape(section_name) + r'\}(.*?)(?=\\section\{|\\chapter\{|$)'
    match = re.search(pattern, content, re.DOTALL)
    return match.group(1).strip() if match else ""

hw_dev = extract_section(content, 'Hardware and Development Specifications')
dir_struct = extract_section(content, 'Project Directory Structure and Organization')
tech_stack = extract_section(content, 'Technology Stack Implementation')
data_pre = extract_section(content, 'Data Preprocessing and Feature Selection Pipelines')
hyper = extract_section(content, 'Hyperparameter Optimization Strategy')
rest_api = extract_section(content, 'REST API Specification and Data Serialization')
frontend_logic = extract_section(content, 'Frontend Logic and Component State Management')
algo_work = extract_section(content, 'Algorithmic Workflows and Engine Instantiation')
deploy = extract_section(content, 'Deployment Mechanics')

# Construct new content
new_content = r"\chapter{IMPLEMENTATION}" + "\n\n"

# 4.1 Introduction
new_content += r"\section{Introduction}" + "\n"
new_content += "This chapter details the practical execution of the theoretical constructs defined in the Analysis and Design phase. It delineates the specific software, hardware, and coding architectures utilized to construct the XAI Decision Support System, providing a comprehensive blueprint of the system's operational deployment.\n\n"

# 4.2 Development Environment
new_content += r"\section{Development Environment}" + "\n"
new_content += r"\subsection{Hardware and Development Specifications}" + "\n" + hw_dev + "\n\n"
new_content += r"\subsection{Technology Stack Implementation}" + "\n" + tech_stack + "\n\n"

# 4.3 System Implementation
new_content += r"\section{System Implementation}" + "\n"
new_content += r"\subsection{Project Directory Structure and Organization}" + "\n" + dir_struct + "\n\n"
new_content += r"\subsection{Data Preprocessing and Feature Selection Pipelines}" + "\n" + data_pre + "\n\n"
new_content += r"\subsection{Hyperparameter Optimization Strategy}" + "\n" + hyper + "\n\n"
new_content += r"\subsection{REST API Specification and Data Serialization}" + "\n" + rest_api + "\n\n"
new_content += r"\subsection{Frontend Logic and Component State Management}" + "\n" + frontend_logic + "\n\n"

# 4.4 Working of the System
new_content += r"\section{Working of the System}" + "\n"
new_content += r"\subsection{Algorithmic Workflows and Engine Instantiation}" + "\n" + algo_work + "\n\n"
new_content += r"\subsection{Deployment Mechanics}" + "\n" + deploy + "\n\n"

with open('chapters/implementation.tex', 'w', encoding='utf-8') as f:
    f.write(new_content)

