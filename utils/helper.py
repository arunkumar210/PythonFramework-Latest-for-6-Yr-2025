import logging
import configparser
import os
from dotenv import load_dotenv
import pandas as pd
import json
# ------------------------
# Logging Setup
# ------------------------
logging.basicConfig(level=logging.INFO,format="%(asctime)s-%(levelname)s-%(message)s")
# ------------------------
# Config and Environment Setup
# ------------------------
config=configparser.ConfigParser()
config.read("config.ini")
load_dotenv()

def get_base_url():
    return config["WEB"].get("base_url")

def get_api_url():
    return config["API"].get("api_base_url")

def get_env_variable(key:str):
    value= os.getenv(key)
    if not value:
        logging.warning(f"Env {key} is not found")
    return value

# ------------------------
# JSON Reader
# ------------------------
def read_json_data(file_path: str) -> dict:
    """Reads JSON file and returns its data as a dictionary."""
    with open(file_path, "r") as file:
        return json.load(file)
# ------------------------
# Excel Reader
# ------------------------ 
def read_excel_data(path:str,sheet:str="Sheet1")->list:
    df=pd.read_excel(path,sheet_name=sheet)
    return df.to_dict(orient="records")
