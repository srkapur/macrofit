from pathlib import Path
from setuptools import setup, find_packages

long_description = Path("README.md").read_text(encoding="utf-8")

setup(
    name="macrofit",
    version="0.1.1",
    author="Sahil Raaj Kapur",
    description="Search for significant ARIMA models on a time series",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/srkapur/macrofit",
    license="MIT",
    packages=find_packages(exclude=["tests*"]),
    python_requires=">=3.10",
    install_requires=[
        "statsmodels>=0.14.0",
        "pandas>=1.5.0",
        "numpy>=1.23.0",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "Topic :: Scientific/Engineering :: Mathematics",
    ],
)