#!/bin/bash
# LaTeX Compilation Script for XAI Capstone Report
# This script compiles the LaTeX source to PDF

cd "$(dirname "$0")" || exit

echo "=========================================="
echo "XAI Capstone Report PDF Compilation"
echo "=========================================="
echo ""
echo "Current directory: $(pwd)"
echo ""

# Check if xelatex is installed
if ! command -v xelatex &> /dev/null; then
    echo "ERROR: xelatex is not installed."
    echo "Please install MiKTeX or TeXLive with xelatex."
    echo ""
    echo "For MiKTeX on Windows:"
    echo "  - Download from: https://miktex.org/download"
    echo "  - Run installer and select 'Install MiKTeX'"
    echo ""
    echo "For TeXLive on Windows/Linux/Mac:"
    echo "  - Download from: https://www.tug.org/texlive/"
    echo ""
    exit 1
fi

echo "Step 1: Running first xelatex pass..."
xelatex -interaction=nonstopmode final_report.tex

echo ""
echo "Step 2: Running bibtex for references..."
bibtex final_report

echo ""
echo "Step 3: Running second xelatex pass..."
xelatex -interaction=nonstopmode final_report.tex

echo ""
echo "Step 4: Running third xelatex pass (for final TOC and references)..."
xelatex -interaction=nonstopmode final_report.tex

echo ""
echo "=========================================="
if [ -f "final_report.pdf" ]; then
    echo "SUCCESS! PDF generated:"
    echo "  File: final_report.pdf"
    echo "  Size: $(du -h final_report.pdf | cut -f1)"
    echo ""
    echo "Cleaning up temporary files..."
    rm -f *.aux *.bbl *.blg *.log *.out *.toc *.lof *.lot *.fls *.fdb_latexmk *.run.xml
    echo "Done!"
else
    echo "ERROR: PDF generation failed."
    echo "Check the .log file for details."
fi
echo "=========================================="
