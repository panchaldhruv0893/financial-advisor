"""Setup configuration"""
from setuptools import setup, find_packages

setup(
    name="financial-advisor",
    version="1.0.0",
    description="AI-powered financial advisor using Groq LLMs",
    author="Dhruv Panchal",
    author_email="panchaldhruv28@gmail.com",
    url="https://github.com/panchaldhruv0893/financial-advisor",
    packages=find_packages(),
    python_requires=">=3.12",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Financial and Insurance Industry",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.12",
    ],
)
