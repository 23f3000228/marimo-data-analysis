# Interactive Data Analysis Marimo Notebook

## Email
23f3000228@ds.study.iitm.ac.in

## Project Overview
Interactive data analysis notebook demonstrating variable relationships and dependencies using Marimo.

## Features
- Interactive slider widget for sample size control
- Dynamic markdown output based on widget state
- Variable dependencies between cells
- Real-time visualization updates
- Synthetic dataset with meaningful relationships

## Notebook Structure
1. **Data Generation**: Creates synthetic regression dataset
2. **Interactive Controls**: Slider for sample size, dropdown for feature selection
3. **Dynamic Analysis**: Statistics and visualizations update based on widget states
4. **Live Reporting**: Markdown cells that reflect current analysis state

## How to Run
```bash
pip install marimo numpy pandas matplotlib seaborn scikit-learn
marimo run analysis.py