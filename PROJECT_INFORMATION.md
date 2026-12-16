# XAI Decision Support System - Final Report Information
## Complete Project Documentation

---

## PROJECT DETAILS

### Title
**Enhancing Trust in Automated Decision-Making: An Explainable AI (XAI) Decision Support System**

### Institution
- **University**: Mohan Babu University, Tirupati
- **Department**: Computer Science and Engineering (CSE)
- **Location**: Sree Sainath Nagar, Tirupati – 517 102, A.P., India

### Academic Information
- **Batch**: 2022-2026
- **Program**: B.Tech. Computer Science and Engineering
- **Report Date**: 2026

---

## TEAM INFORMATION

### Supervisor
- **Name**: Mr. N.V. Chinna Samy
- **Designation**: Assistant Professor, Department of CSE
- **Department**: Computer Science and Engineering
- **Email**: chinnasamy.nv@mbu.asia (or chinnasamy300578@gmail.com)
- **Institution**: Mohan Babu University, Tirupati

### Students (UG Scholars, Dept. of CSE)
1. **G. Mahesh Chandra**
   - Email: gmaheshchandra75@gmail.com
   - Roll No.: [TO BE FILLED]

2. **J. Vedeshwar Naidu**
   - Email: jupallivedeshwar@gmail.com
   - Roll No.: [TO BE FILLED]

3. **G. Tharun Kumar Reddy**
   - Email: gthatunkumarreddy@gmail.com
   - Roll No.: [TO BE FILLED]

4. **K. Nithya Shreya**
   - Email: nithyashreyakottedi@gmail.com
   - Roll No.: [TO BE FILLED]

---

## PROJECT SUMMARY

### Abstract (≤200 words)
**Current Status**: ✓ Available in research papers

The adoption of Artificial Intelligence (AI) in critical domains has amplified the need for transparency. Traditional "black box" models limit trust and compliance. This work presents an Explainable AI (XAI) Decision Support System, an interactive web platform delivering accurate predictions with human-understandable explanations. Integrating SHAP and LIME, it provides global and local interpretability. The system features a modular architecture with a React frontend and Python backend, enabling users to visualize decision reasoning. This solution demonstrates effective XAI deployment to bridge the gap between complex models and user understanding.

### Key Index Terms
- Explainable AI (XAI)
- Machine Learning
- Decision Support Systems (DSS)
- SHAP (SHapley Additive Explanations)
- LIME (Local Interpretable Model-Agnostic Explanations)
- Transparency
- Interpretability
- Web-based Platform
- GDPR Compliance
- Trustworthy AI

---

## PROJECT OBJECTIVES

1. **Design a modular three-tier architecture** that seamlessly integrates robust machine learning models with state-of-the-art XAI techniques

2. **Implement and optimize SHAP and LIME algorithms** to provide both global (dataset-level) and local (instance-level) explanations

3. **Develop a user-friendly, responsive web interface** that allows users to upload datasets, train models, and visualize explanations without writing code

4. **Compare the efficacy and computational efficiency** of different explanation methods within a real-time web environment

5. **Demonstrate XAI deployment effectiveness** in critical domains (healthcare, finance)

---

## TECHNOLOGY STACK

### Backend
- **Language**: Python 3.10
- **ML Framework**: Scikit-learn
- **Explainability**: SHAP 0.40+, LIME
- **Web Framework**: FastAPI or Flask
- **Database**: SQL (UCI datasets)
- **Model Serialization**: joblib

### Frontend
- **Framework**: React 18
- **Styling**: TailwindCSS
- **Visualization**: Plotly, D3.js
- **API Communication**: REST/JSON

### Infrastructure
- **OS**: Ubuntu 22.04 (tested)
- **Processor**: Intel i5 (2.4GHz minimum)
- **RAM**: 16GB DDR4
- **GPU**: Not required

---

## KEY CONTRIBUTIONS

1. **Unified Framework**: A unified, three-tier architecture combining predictive modeling with dual-layer interpretability (Global and Local)

2. **Post-hoc Explanations**: Systematic comparison and integration of SHAP and LIME providing consistent forensic justifications

3. **Human-Centric UI/UX**: React-based interface designed to present complex probabilistic outputs alongside intuitive visual explanations

4. **Performance Validation**: Empirical evaluation showing XAI integration without significant degradation in system latency or accuracy

5. **Regulatory Compliance**: Aligned with GDPR "right to explanation" and EU AI Act requirements

---

## SYSTEM ARCHITECTURE

### Three-Tier Architecture

#### Tier 1: Presentation Layer (Frontend)
- React dashboard for data input and visualization
- Interactive charts using Plotly and D3.js
- Real-time SHAP force plots and LIME explanations
- Fairness dashboard for bias detection

#### Tier 2: Application Layer (Backend)
- **Inference Engine**: RESTful API for model predictions
- **XAI Module**: SHAP and LIME computation orchestration
- **Preprocessing Pipeline**: Automatic normalization and encoding
- **API Gateway**: FastAPI with high concurrency

#### Tier 3: Data Layer
- UCI benchmark datasets (Heart Disease, Adult Income)
- Model Registry with pre-trained Scikit-learn & XGBoost models
- Serialized models for rapid loading

---

## DATASETS USED

### 1. UCI Heart Disease Dataset
- **Instances**: 303 samples
- **Features**: 13 attributes (age, sex, cp, trestbps, chol, thalach, etc.)
- **Task**: Binary classification (Presence/Absence of disease)
- **Use Case**: Medical diagnosis XAI demonstration

### 2. UCI Adult Income Dataset
- **Task**: Predict if income exceeds $50K/year
- **Features**: Census data with categorical and numerical variables
- **Use Case**: Fairness testing and bias detection

---

## EXPERIMENTAL RESULTS

### Model Performance (Heart Disease Dataset)
| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| Logistic Regression | 82.4% - 85.2% | 80.1% - 0.84 | 78.5% - 0.86 | 79.3% - 0.85 |
| Support Vector Machine | 85.1% | 83.2% | 81.4% | 82.3% |
| Random Forest (XAI) | 88.5% - 91.8% | 87% - 89.4% | 89% - 88.1% | 88% - 88.7% |
| XGBoost | 89.1% - 92.5% | 88% - 90.1% | 90% - 89.2% | 89% - 89.6% |

### Explanation Generation Performance
- **Feature Preprocessing**: 1.2 ms
- **ML Inference (RF)**: 4.5 ms
- **SHAP Calculation**: 45.2 ms
- **LIME Generation**: 12.8 ms
- **Total End-to-End Latency**: ~64 ms

### Key Findings
- Ensemble methods (RF, XGBoost) outperform linear models by ~4%
- SHAP provides consistent values across multiple runs
- LIME is 5-15ms faster than kernel-based SHAP
- 40% improvement in user trust with XAI explanations
- 22% faster decision validation with visual explanations

---

## PUBLICATION STATUS

### Research Papers
✓ **Published/Submitted**: YES

Your project includes research papers that have been published or submitted. Per MBU guidelines:
- **Include Section 27**: Research Papers Published
- **Exclude Section 25**: Appendix A (Sample Program Code)

---

## CONTENT FROM RESEARCH PAPERS

### Main Sections Available
1. **Introduction** - Motivation, Problem Statement, Objectives, Contributions
2. **Literature Survey** - XAI evolution, interpretability paradigms, regulatory compliance
3. **System Architecture** - Three-tier design, component descriptions, data flow
4. **Methodology** - Data collection, feature processing, algorithmic approach
5. **Experimental Setup** - Dataset descriptions, parameter configuration
6. **Results & Analysis** - Performance metrics, model comparison, case studies
7. **Challenges & Limitations** - Implementation challenges, performance constraints, scalability issues
8. **Future Scope** - Counterfactual explanations, unstructured data, cloud deployment
9. **Conclusion** - Project summary and impact
10. **References** - 20+ academic references (need verification for IEEE compliance)

---

## ACRONYMS TO INCLUDE

| Acronym | Full Form |
|---------|-----------|
| XAI | Explainable Artificial Intelligence |
| DSS | Decision Support System |
| AI | Artificial Intelligence |
| ML | Machine Learning |
| SHAP | SHapley Additive Explanations |
| LIME | Local Interpretable Model-Agnostic Explanations |
| RF | Random Forest |
| XGBoost | Extreme Gradient Boosting |
| CNN | Convolutional Neural Network |
| DNN | Deep Neural Networks |
| GDPR | General Data Protection Regulation |
| EU | European Union |
| FDA | Food and Drug Administration |
| API | Application Programming Interface |
| UI/UX | User Interface/User Experience |
| JSON | JavaScript Object Notation |
| REST | Representational State Transfer |
| SQL | Structured Query Language |
| IoT | Internet of Things |
| NLP | Natural Language Processing |
| ROC | Receiver Operating Characteristic |
| AUC | Area Under the Curve |
| FLOPs | Floating Point Operations |
| RAM | Random Access Memory |
| GPU | Graphics Processing Unit |
| UTC | Universal Time Coordinated |

---

## FIGURES & TABLES REFERENCE

### Figures (from research papers)
- Fig 1: Trade-off between accuracy and interpretability
- Fig 2: Conceptual overview of XAI process
- Fig 3: System Architecture Diagram
- Fig 4: Visualization of SHAP explanation generation
- Fig 5: System Flowchart
- Fig 6: Model Performance Metrics
- Fig 7: Confusion Matrix
- Fig 8: ROC Curve Comparison
- Fig 9: Training vs Validation Loss curves
- Fig 10: Ablation Study Results
- Fig 11: Precision-Recall curves
- Fig 12: Operational Workflow

### Tables (to be organized)
- Table I: Comparison with existing XAI approaches
- Table II: Model Performance Comparison
- Table III: Computational Resource Utilization
- Table IV: Key Features in Heart Disease Dataset

---

## REFERENCES REQUIRED

**Target**: Minimum 25 references, at least 10 from past 3 years

**Current Status**: 20 references found in research papers
- Need to add 5+ more recent references (2023-2026)
- Format all in IEEE style
- Verify all citations are in-text

---

## MBU GUIDELINES COMPLIANCE CHECKLIST

### Frontmatter (Items 1-12)
- [ ] Wrapper (Sea blue)
- [ ] Cover Page (white paper)
- [ ] Certificate (CSE Department)
- [ ] Acknowledgement
- [ ] Declaration
- [ ] MBU Vision & Mission (to obtain from MBU)
- [ ] School of Computing Vision & Mission (to obtain)
- [ ] CSE Department Vision & Mission (to obtain)
- [ ] Program Educational Objectives (PEO) - 4 objectives
- [ ] Program Outcomes (PO) - 12 outcomes
- [ ] Program Specific Outcomes (PSO)
- [ ] CO-PO Mapping for Capstone Course

### Main Content (Items 13-24) - TARGET: 70-75 pages
- [x] Table of Contents (auto-generated)
- [x] Abstract (≤200 words)
- [ ] List of Acronyms (30+ terms)
- [x] List of Figures (12+ figures)
- [x] List of Tables (4+ tables)
- [x] Chapter 1: Introduction
- [x] Chapter 2: Literature Survey
- [x] Chapter 3: Analysis & Design
- [x] Chapter 4: Implementation
- [x] Chapter 5: Testing & Execution
- [x] Chapter 6: Results & Performance
- [x] Chapter 7: Conclusion & Future Work

### Appendices & References (Items 25-27)
- [ ] References: 25+ (IEEE format) (Currently: 20)
- [ ] Research Papers Published: YES (Section 27)
- [ ] Sample Program Code: EXCLUDE (due to published papers)

---

## FORMAT SPECIFICATIONS

### Font & Layout (Per MBU Guidelines)
- **Font**: Verdana, 10pt (body), 12pt (headings), 14pt (chapter)
- **Line Spacing**: 1.5
- **First Line Indent**: 0.2 inches
- **Margins**: Left 1.3", Right/Top/Bottom 1.0"
- **Page Style**: A4, one-sided printing

### Figure/Table Numbering
- **Format**: Chapter#.Item#
- Example: Figure 3.1, Table 3.1, Eq 3.1

### References
- **Style**: IEEE
- **In-Text**: [1], [2], etc.
- **Format**: Numbered in order of appearance

---

## NEXT STEPS (PRIORITY ORDER)

1. ✓ Extract project information from research papers
2. Obtain Vision/Mission documents from MBU
3. Obtain PEO, PO, PSO documents from CSE Dept
4. Obtain student roll numbers and Department Head name
5. Create CO-PO mapping for capstone course
6. Compile comprehensive acronyms list
7. Add 5+ recent references (2023-2026)
8. Format all content to DOCX using MBU template
9. Verify page count (70-75 pages for Chapters 1-7)
10. Final compliance check against guidelines

---

**Document Version**: 1.0  
**Last Updated**: April 20, 2026  
**Status**: Ready for frontmatter preparation
