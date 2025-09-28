# Setuptools-based --> works well with pip and virtual environments
from setuptools import setup, find_packages

"""
setup.py
--------
This file allows your project to be installed as a package and
enables imports like:  from project.src.module import something

You can also use this for pip installation:
    pip install -e .
"""

setup(
    name="mlops_project_template",  # change to your repo/project name
    version="0.1.0",
    description="Production-ready MLOps project template",
    author="Your Name",
    packages=find_packages(where="src"),  # looks inside /src for packages
    package_dir={"": "src"},  # base folder for imports
    include_package_data=True,
    install_requires=[
        "fastapi",
        "uvicorn",
        "pandas",
        "scikit-learn",
        "xgboost",
        "pyyaml",
        "pytest",
    ],
    python_requires=">=3.8",
)
