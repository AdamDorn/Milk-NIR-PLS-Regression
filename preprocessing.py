"""Spectral preprocessing functions and transformers for milk NIR models."""

import numpy as np
from scipy.signal import savgol_filter
from sklearn.base import BaseEstimator, TransformerMixin

# Define approximate instrument wavelength coordinates
wavelengths = np.linspace(960, 1690, 256).round(2)

"""Spectral preprocessing functions and transformers for milk NIR models."""

import numpy as np
from scipy.signal import savgol_filter
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.utils.validation import check_is_fitted


# Define approximate instrument wavelength coordinates
wavelengths = np.linspace(960, 1690, 256).round(2)


# Convert percentage transmittance to absorbance
def absorbance(X):
    return -np.log10(np.asarray(X) / 100)


# Apply Savitzky-Golay smoothing
def smoothing(X):
    return savgol_filter(X, window_length=11, polyorder=2, axis=1)


# Apply Standard Normal Variate
def snv(X):
    X = np.asarray(X)
    mean = X.mean(axis=1, keepdims=True)
    std = X.std(axis=1, keepdims=True)

    return (X - mean) / std


# Apply Savitzky-Golay first derivative
def first_derivative(X):
    return savgol_filter(
        X, window_length=11, polyorder=2, deriv=1, delta=(1690 - 960) / 255, axis=1
    )


# Define Multiplicative Scatter Correction transformer
class MSC(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        # Calculate reference spectrum from training data
        X = np.asarray(X)
        self.reference_ = X.mean(axis=0)

        return self

    def transform(self, X):
        # Verify that the transformer has been fitted
        check_is_fitted(self, "reference_")

        X = np.asarray(X)
        corrected = np.zeros_like(X, dtype=float)

        # Apply scatter correction to each spectrum
        for i, spectrum in enumerate(X):
            slope, intercept = np.polyfit(self.reference_, spectrum, 1)

            corrected[i] = (spectrum - intercept) / slope

        return corrected


# Define wavelength selection transformer
class WavelengthSelector(TransformerMixin, BaseEstimator):
    def __init__(self, region="full"):
        self.region = region

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        X = np.asarray(X)

        # Define wavelength selection masks
        regions = {
            "full": ((wavelengths >= 960) & (wavelengths <= 1690)),
            "short": wavelengths <= 1350,
            "ch_overtone": ((wavelengths >= 1100) & (wavelengths <= 1350)),
            "long": wavelengths >= 1500,
            "exclude_water": ((wavelengths <= 1350) | (wavelengths >= 1500)),
        }

        # Return selected spectral channels
        return X[:, regions[self.region]]
