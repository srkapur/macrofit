from setuptools import setup, find_packages

setup(
    name="macrofit",
    version="0.1.0",
    author="Sahil Raaj Kapur",
    description="Search for significant ARIMA models on a time series",
    packages=find_packages(exclude=["tests*"]),
    python_requires=">=3.10",
    install_requires=[
        "statsmodels>=0.14.0",
        "pandas>=1.5.0",
        "numpy>=1.23.0",
    ],
)