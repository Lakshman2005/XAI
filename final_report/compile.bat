@echo off
REM LaTeX Compilation Script for XAI Capstone Report
REM This batch script compiles the LaTeX source to PDF on Windows
REM Requires: MiKTeX or TeX Live with xelatex installed

echo.
echo ==========================================
echo XAI Capstone Report PDF Compilation
echo ==========================================
echo.

REM Check if xelatex is installed
where xelatex >nul 2>nul
if errorlevel 1 (
    echo ERROR: xelatex not found in PATH
    echo.
    echo Please install MiKTeX or TeX Live:
    echo.
    echo For MiKTeX (Recommended):
    echo   - Download from: https://miktex.org/download
    echo   - Run the installer and select "Install MiKTeX"
    echo   - Choose "Complete" or ensure xelatex is selected
    echo.
    echo For TeX Live:
    echo   - Download from: https://www.tug.org/texlive/
    echo   - Run the installer
    echo.
    pause
    exit /b 1
)

cd /d "%~dp0"
echo Current directory: %cd%
echo.

echo Step 1: Running first xelatex pass...
xelatex.exe -interaction=nonstopmode final_report.tex
if errorlevel 1 (
    echo ERROR: First xelatex pass failed
    pause
    exit /b 1
)

echo.
echo Step 2: Running bibtex for references...
bibtex.exe final_report
if errorlevel 1 (
    echo WARNING: bibtex execution had issues
)

echo.
echo Step 3: Running second xelatex pass...
xelatex.exe -interaction=nonstopmode final_report.tex
if errorlevel 1 (
    echo ERROR: Second xelatex pass failed
    pause
    exit /b 1
)

echo.
echo Step 4: Running third xelatex pass ^(final TOC and references^)...
xelatex.exe -interaction=nonstopmode final_report.tex
if errorlevel 1 (
    echo ERROR: Third xelatex pass failed
    pause
    exit /b 1
)

echo.
echo ==========================================
if exist "final_report.pdf" (
    echo SUCCESS! PDF generated:
    echo   File: final_report.pdf
    for %%A in ("final_report.pdf") do (
        echo   Size: %%~zA bytes
    )
    echo.
    echo Cleaning up temporary files...
    del /q *.aux *.bbl *.blg *.log *.out *.toc *.lof *.lot *.fls *.fdb_latexmk *.run.xml 2>nul
    echo Done!
    echo.
    echo You can now open final_report.pdf
) else (
    echo ERROR: PDF generation failed
    echo Check the .log file for details
)
echo ==========================================
echo.
pause
