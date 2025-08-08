# 📦 STEP 1: Import necessary modules
import os
from pathlib import Path
import logging

# 🧾 STEP 2: Setup logging to include timestamps in each message
# This helps track when each file or folder is created
logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s:')

# 🧠 STEP 3: Define the main project package name
# All core code will live inside src/textSummarizer/
project_name = "textSummarizer"

# 📁 STEP 4: List of all files and folders to create
# This is the project skeleton — each file has a specific role

list_of_files = [
    # 🔧 GitHub workflow folder (for CI/CD automation later)
    ".github/workflows/.gitkeep",                 

    # 📦 Main package initializer — makes 'textSummarizer' a Python package
    f"src/{project_name}/__init__.py",           

    # 🧩 Components folder — for modular parts like encoders, decoders, etc.
    f"src/{project_name}/components/__init__.py",

    # 🛠️ Utilities folder — for helper functions
    f"src/{project_name}/utils/__init__.py",

    # 📚 Common utility functions — e.g., file I/O, text cleaning
    f"src/{project_name}/utils/common.py",       

    # 📝 Logging helpers — for custom logging setup
    f"src/{project_name}/logging/__init__.py",   

    # ⚙️ Configuration folder — for loading config files
    f"src/{project_name}/config/__init__.py",

    # 📄 Configuration loader — parses YAML or JSON configs
    f"src/{project_name}/config/configuration.py", 

    # 🔄 Pipeline folder — orchestrates summarization steps
    f"src/{project_name}/pipeline/__init__.py",  

    # 🧱 Entity folder — for dataclasses or structured data models
    f"src/{project_name}/entity/__init__.py",    

    # 📌 Constants folder — stores fixed values like paths or keys
    f"src/{project_name}/constants/__init__.py", 

    # 🧾 Runtime configuration file — stores environment settings
    "config/config.yaml",                        

    # ⚙️ Model hyperparameters — e.g., learning rate, batch size
    "params.yaml",                               

    # 🚀 API entry point — serves the model via FastAPI or Flask
    "app.py",                                    

    # 🧪 CLI entry point — runs the pipeline manually
    "main.py",                                   

    # 📦 Docker configuration — containerizes the app
    "Dockerfile",                                

    # 📋 Dependency list — used with pip to install packages
    "requirements.txt",                          

    # 🛠️ Optional packaging metadata — for pip install
    "setup.py",                                  

    # 🔬 Jupyter notebook — for experiments and prototyping
    "research/trials.ipynb",                     
]

# 🏗️ STEP 5: Loop through each file path and create folders/files
for filepath in list_of_files:
    filepath = Path(filepath)  # Convert string to Path object

    filedir = filepath.parent  # Get the folder part of the path
    filename = filepath.name   # Get the file name

    # 📂 STEP 6: Create the directory if it's not the root folder
    if filedir != Path('.'):
        filedir.mkdir(parents=True, exist_ok=True)
        logging.info(f"Creating directory: {filedir} for the file {filename}")

    # 📄 STEP 7: Create the file if it doesn't exist or is empty
    if (not filepath.exists()) or (filepath.stat().st_size == 0):
        filepath.touch(exist_ok=True)
        logging.info(f"Creating empty file: {filepath}")
    else:
        logging.info(f"{filename} already exists")

# 📘 SECTION: Explanation of Each File and Folder

"""
.github/workflows/.gitkeep
    - Keeps the workflows folder in version control until actual CI/CD files are added.

src/textSummarizer/__init__.py
    - Initializes the main package. You can expose key functions here.

src/textSummarizer/components/__init__.py
    - For modular components like encoders, decoders, etc.

src/textSummarizer/utils/__init__.py
    - Initializes the utilities folder.

src/textSummarizer/utils/common.py
    - Common helper functions used across the project.

src/textSummarizer/logging/__init__.py
    - For custom logging setup.

src/textSummarizer/config/__init__.py
    - Initializes the configuration folder.

src/textSummarizer/config/configuration.py
    - Loads and parses configuration files (e.g., YAML).

src/textSummarizer/pipeline/__init__.py
    - Orchestrates the summarization pipeline steps.

src/textSummarizer/entity/__init__.py
    - Defines structured data models using dataclasses.

src/textSummarizer/constants/__init__.py
    - Stores fixed values like paths, keys, etc.

config/config.yaml
    - Runtime settings like input/output paths.

params.yaml
    - Model hyperparameters for training and tuning.

app.py
    - Entry point for serving the model as an API.

main.py
    - CLI or script to run the summarization pipeline.

Dockerfile
    - Containerizes the project for deployment.

requirements.txt
    - Lists Python dependencies for pip installation.

setup.py
    - Optional metadata for packaging the project.

research/trials.ipynb
    - Notebook for experiments and prototyping.
"""