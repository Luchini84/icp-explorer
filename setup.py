"""Setup script for ICP Explorer CLI."""
from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README-CLI.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="icp-explorer-cli",
    version="1.0.0",
    author="Cristiano Luchini",
    description="CLI tool for running AI trauma-aware experiments at scale",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/icp-explorer",
    py_modules=["experiments_cli"],
    python_requires=">=3.8",
    install_requires=[
        "click>=8.1.0",
        "httpx>=0.27.0",
        "python-dotenv>=1.0.0",
    ],
    entry_points={
        "console_scripts": [
            "icp-experiments=experiments_cli:cli",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    keywords="ai safety, prompt injection, data quality, research",
)

