#!/bin/bash
# MNRAS Manuscript LaTeX compilation pipeline

echo "======================================================="
echo " MNRAS LaTeX Compilation Script"
echo "======================================================="

# Check for pdflatex
if ! command -v pdflatex &> /dev/null
then
    echo "Error: pdflatex could not be found. Please install a TeX distribution (e.g., TeX Live)."
    exit 1
fi

echo "Step 1: Running pdflatex on manuscript..."
pdflatex -interaction=nonstopmode manuscript-v7.1.tex

# If bibtex is needed
if [ -f "manuscript-v7.1.aux" ]; then
    echo "Step 2: Running bibtex..."
    bibtex manuscript-v7.1.aux
fi

echo "Step 3: Running pdflatex (second pass)..."
pdflatex -interaction=nonstopmode manuscript-v7.1.tex

echo "Step 4: Running pdflatex (third pass for references)..."
pdflatex -interaction=nonstopmode manuscript-v7.1.tex

echo "Step 5: Compiling Supplementary Material..."
pdflatex -interaction=nonstopmode supp-v7.1.tex
pdflatex -interaction=nonstopmode supp-v7.1.tex

echo "======================================================="
echo " Compilation completed successfully!"
echo " Output files: galaxy-structural-manuscript-v7.1.pdf, galaxy-supplement-v7.1.pdf"
echo "======================================================="
