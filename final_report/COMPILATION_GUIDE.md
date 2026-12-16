# LaTeX to PDF Compilation Guide
## XAI Capstone Report - final_report.pdf

---

## Prerequisites

### Option 1: MiKTeX (Windows/Linux/Mac) - **RECOMMENDED**

1. **Download MiKTeX**:
   - Go to: https://miktex.org/download
   - Download MiKTeX Installer

2. **Install MiKTeX**:
   - Run the installer
   - Choose "Complete" installation or ensure these packages are selected:
     - `fontspec` (for Verdana font)
     - `biblatex` (for IEEE references)
     - `setspace` (for line spacing)
     - `geometry` (for page margins)
     - `titlesec` (for chapter/section formatting)
     - `hyperref` (for hyperlinks)
     - `graphicx` (for images)
     - `fancyhdr` (for headers/footers)
     - `extreport` (document class)

3. **Verify Installation**:
   ```bash
   xelatex --version
   ```

### Option 2: TeX Live (All Platforms)

1. **Download TeX Live**:
   - Go to: https://www.tug.org/texlive/
   - Download for your OS

2. **Install TeX Live**:
   - Run the installer (includes all required packages)

3. **Verify Installation**:
   ```bash
   xelatex --version
   ```

---

## Compilation Steps

### On Windows:
1. **Navigate to** `final_report/` directory
2. **Double-click** `compile.bat`
3. **Wait** for compilation to complete (2-3 minutes)
4. **Open** `final_report.pdf` when done

### On Linux/Mac:
1. **Open Terminal** and navigate to `final_report/` directory
2. **Run**:
   ```bash
   bash compile.sh
   ```
3. **Wait** for compilation to complete
4. **Open** `final_report.pdf`

### Manual Compilation (Any OS):
```bash
cd final_report/

# Step 1: First xelatex pass
xelatex -interaction=nonstopmode final_report.tex

# Step 2: Generate bibliography
bibtex final_report

# Step 3: Second xelatex pass
xelatex -interaction=nonstopmode final_report.tex

# Step 4: Third xelatex pass (for TOC)
xelatex -interaction=nonstopmode final_report.tex

# Optional: Clean temporary files
rm -f *.aux *.bbl *.blg *.log *.out *.toc *.lof *.lot
```

---

## Compilation Details

### Why Multiple Passes?
- **Pass 1**: LaTeX reads the source and creates structure
- **Pass 2**: bibtex processes the bibliography
- **Pass 3**: LaTeX integrates bibliography with text
- **Pass 4**: LaTeX updates table of contents and cross-references

### Why xelatex?
- Supports TrueType fonts (Verdana) natively
- Better Unicode support
- Required for the fontspec package used in this document

---

## Output File

**Filename**: `final_report.pdf`  
**Location**: `final_report/` directory  
**Expected Size**: 5-15 MB (depending on figures)  
**Pages**: ~100-110 pages (per MBU guidelines)

---

## Troubleshooting

### Error 1: "xelatex not found"
**Solution**: Install MiKTeX or TeX Live (see Prerequisites)

### Error 2: "Package fontspec not found"
**Solution**: MiKTeX may need to install fonts. When prompted, click "Install" to download missing packages automatically.

### Error 3: "Cannot find logo.png"
**Solution**: Ensure `media/logo.png` exists in the same directory. If missing:
1. Download MBU logo
2. Place in `final_report/media/` directory
3. Recompile

### Error 4: "Undefined control sequence"
**Solution**: 
- Ensure all required packages are installed
- In MiKTeX: Settings → Packages → Update packages
- In TeX Live: Run `tlmgr update --all`

### Error 5: "Bibliography entries not showing"
**Solution**: Ensure `references.bib` is in the same directory as `final_report.tex`

### Error 6: PDF compiled but formatting looks wrong
**Solution**:
- Verify Verdana font is installed on system
- Try substitute font: In final_report.tex, change:
  ```latex
  \setmainfont{Verdana}
  % to
  \setmainfont{Arial}  % or Liberation Sans
  ```

---

## File Structure

```
final_report/
├── compile.bat              # Windows compilation script
├── compile.sh               # Linux/Mac compilation script
├── final_report.tex         # Main document file
├── frontmatter.tex          # Cover, cert, acknowledgment
├── references.bib           # Bibliography (31 references)
├── chapters/
│   ├── introduction.tex
│   ├── literature_survey.tex
│   ├── analysis_design.tex
│   ├── implementation.tex
│   ├── testing.tex
│   ├── results.tex
│   └── conclusion.tex
├── media/
│   ├── logo.png             # MBU logo (required)
│   ├── figures/             # Project figures/diagrams
│   └── ...
└── final_report.pdf         # **OUTPUT FILE** (generated)
```

---

## Final Steps After Compilation

1. **Verify PDF Quality**:
   - Open `final_report.pdf` in Adobe Reader or browser
   - Check:
     - All pages present (should be 100-110)
     - Verdana font is used throughout
     - Figures are properly displayed
     - References are formatted correctly

2. **Page Count Check**:
   - Chapters 1-7 should be 70-75 pages
   - Total should be 100-110 pages

3. **Format Verification**:
   - Margins appear correct (1.3" left, 1" right/top/bottom)
   - Headers show chapter names
   - Footers show "Dept. of CSE" and page numbers
   - Line spacing is 1.5

4. **Submit to Supervisor**:
   - Send PDF to supervisor for review
   - Address any feedback
   - Proceed to final printing

---

## Next Steps

After PDF is successfully generated:

1. **Print Draft**:
   - Print on white A4 paper (one-sided)
   - Verify output quality

2. **Get Supervisor Approval**:
   - Submit PDF to Mr. N.V. Chinna Samy
   - Obtain approval before final printing

3. **Final Printing** (if approved):
   - Print hard copies:
     - 1 copy per student (4 total)
     - 1 copy for supervisor
   - Use white paper
   - One-sided printing

4. **Binding**:
   - Professional hard binding
   - Sea blue wrapper/cover
   - Spine text: "2022–2026 / B.Tech.–CSE / [Batch Code] / [Title]"

5. **Submission**:
   - Soft copy to supervisor and section coordinator
   - Hard copy to each student
   - Hard copy to supervisor (on request)

---

## Support

If you encounter issues:
1. Check the error message in the `.log` file
2. Verify all required files are present
3. Ensure MiKTeX/TeX Live is properly installed
4. Try recompiling with `--interaction=batchmode` removed for more detail

**Contact**:
- Supervisor: Mr. N.V. Chinna Samy
- Academic Office: MBU Academic Affairs
- IT Support: [MBU IT Department]

---

**Document Version**: 1.0  
**Last Updated**: April 20, 2026  
**Status**: Ready for Compilation
