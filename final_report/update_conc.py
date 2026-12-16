import re

with open('chapters/conclusion.tex', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace(r'\chapter{CONCLUSION AND FUTURE WORK}', r'\chapter{CONCLUSIONS AND FUTURE WORK}')
if r'\chapter{CONCLUSIONS AND FUTURE WORK}' not in content:
    content = content.replace(r'\chapter{CONCLUSION}', r'\chapter{CONCLUSIONS AND FUTURE WORK}')

content = content.replace(r'\section{Conclusion}', r'\section{Conclusions}')
content = content.replace(r'\section{Scope for Future Work}', r'\section{Future Work}')

with open('chapters/conclusion.tex', 'w', encoding='utf-8') as f:
    f.write(content)

