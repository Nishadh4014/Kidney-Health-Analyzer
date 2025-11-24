import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO,format="[%(asctime)s]: %(message)s")

project_name = "Kidney-Health-Analyzer"


list_of_files = [
    ".github/workflows/.gitkeep",  # The purpose of creating this file is to keep the workflow directory non-empty and force git to track it
    f"src/{project_name}/__init__.py",  # The purpose of creating this file is to make the src directory a Python package
    f"src/{project_name}/components/__init__.py",  # The purpose of creating this file is to make the components directory a Python package
    f"src/{project_name}/utils/__init__.py",  # The purpose of creating this file is to make the utils directory a Python package
    f"src/{project_name}/config/__init__.py",  # The purpose of creating this file is to make the config directory a Python package
    f"src/{project_name}/config/configuration.py",  # The purpose of creating this file is to define the configuration for the project
    f"src/{project_name}/pipeline/__init__.py",  # The purpose of creating this file is to make the pipeline directory a Python package
    f"src/{project_name}/entity/__init__.py",  # The purpose of creating this file is to make the entity directory a Python package
    f"src/{project_name}/constants/__init__.py",  # The purpose of creating this file is to make the constants directory a Python package
    "config/config.yaml",  # The purpose of creating this file is to store the configuration for the project
    "dvc.yaml",  # The purpose of creating this file is to store the DVC configuration for the project
    "params.yaml",  # The purpose of creating this file is to store the parameters for the project
    "requirements.txt",  # The purpose of creating this file is to store the requirements for the project
    "setup.py",  # The purpose of creating this file is to store the setup for the project
    "research/trials.ipynb",  # The purpose of creating this file is to store the research for the project
    "templates/index.html"  # The purpose of creating this file is to store the templates for the project
]

for file_path in list_of_files:
    file_path = Path(file_path)
    file_dir, file_name = os.path.split(file_path)

    if file_dir != "":
        os.makedirs(file_dir, exist_ok=True)
        logging.info(f"Creating directory: {file_dir} for file: {file_name}")
    
    if (not os.path.exists(file_path)) or (os.path.getsize(file_path) == 0):
        with open(file_path, "w") as f:
            pass
        logging.info(f"Creating empty file: {file_path}")
    else:
        logging.info(f"File already exists: {file_path}")



