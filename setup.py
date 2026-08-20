from setuptools import setup, find_packages

setup(
    name="resume-agent",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "pdfplumber>=0.11.4",
        "python-docx>=1.1.2",
        "fastapi>=0.115.0",
        "uvicorn>=0.30.6",
        "google-genai>=0.2.0",
        "pydantic>=2.9.2",
        "python-multipart>=0.0.9",
        "python-dotenv>=1.0.1",
    ],
    entry_points={
        "console_scripts": [
            "resume-agent=src.cli:main",
        ]
    },
    author="Antigravity",
    description="Grounded, Evidence-Backed Resume-to-JD Fit Scorer",
)
