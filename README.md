# Milk-NIR-PLS-Regression
# Milk Composition Prediction Using NIR Spectroscopy and Machine Learning

## Project Overview

This project develops and evaluates partial least squares (PLS) regression models for predicting milk composition using near-infrared (NIR) spectroscopy.

The project integrates food science, analytical chemistry, chemometrics, and machine learning to demonstrate a reproducible analytical workflow.

## Business Application

Rapid, nondestructive compositional analysis has potential applications in dairy manufacturing, including:

- Raw material characterization
- Process monitoring and optimization
- Quality control
- Reduced reliance on conventional laboratory testing
- Improved operational decision-making

## Dataset

- 1,224 milk observations
- 41 dairy cows
- Eight weeks of data collection
- 256 spectral channels
- Approximate spectral range: 960–1690 nm

**Source:** [Zenodo — Milk NIR Dataset](https://zenodo.org/records/8263430)

## Machine Learning Methodology

- Data integrity and exploratory analysis
- Spectral preprocessing
- Chronological training and testing partition
- Expanding-window cross-validation
- PLS regression
- Ranked hyperparameter optimization
- MLflow experiment tracking
- Independent temporal test evaluation
- Variable importance in projection (VIP)
- Model persistence and standalone inference

A total of 9,000 model configurations were evaluated across three prediction targets, resulting in 36,000 cross-validation fits.

## Model Performance

| Target | PLS Components | RMSECV | RMSEP | Test R² |
|---|---:|---:|---:|---:|
| Fat | 9 | 0.0720 | 0.1090 | 0.9801 |
| Protein | 21 | 0.0531 | 0.0704 | 0.9558 |
| Lactose | 21 | 0.0750 | 0.0709 | 0.8343 |

Multiplicative scatter correction (MSC) was selected as the optimal preprocessing method for all three prediction targets.

## Technology Stack

- Python
- NumPy
- Pandas
- SciPy
- Scikit-learn
- Matplotlib
- Seaborn
- MLflow
- Joblib
- Jupyter Notebook
- Visual Studio Code

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Download `data_table.csv` from the dataset source and place it in the project root.

## Model Inference

Execute the standalone inference script:

```bash
python predict.py
```

Example output:

```text
Fat: 3.669%
Protein: 3.693%
Lactose: 4.493%
```

## Model Limitations

- Models were evaluated using a chronological test partition within the same herd.
- Generalization across herds, instruments, and manufacturing environments requires additional validation.
- Wavelength coordinates are approximate.
- Exploratory analysis preceded the chronological partition.
- Reference measurement variability and sample presentation may influence predictive performance.
- Saved model files should only be loaded from trusted sources.

## Conclusion

This project demonstrates an end-to-end chemometric machine learning workflow, from spectral exploration and model optimization through model interpretation, persistence, and standalone inference.

The results demonstrate the potential of NIR spectroscopy and PLS regression for rapid milk composition prediction.

## Author

Adam Dorn

Food Science | Analytical Chemistry | Data Science | Machine Learning

## Dataset Attribution and Licensing

This project utilizes the following publicly available research dataset:

Diaz-Olivares, J. A., van Nuenen, A., Gote, M. J., Fonseca Diaz, V., Saeys, W., Adriaens, I., & Aernouts, B. (2023). *Near-infrared spectra dataset of milk composition in transmittance mode* (Version 0.0.1). Zenodo.

- DOI: https://doi.org/10.5281/zenodo.8263430
- License: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

The original dataset is not redistributed within this repository. Spectral transformations, statistical analysis, model development, and interpretation were performed as part of this independent machine learning project.
