import json 
from json import tool

@tool
def get_dbt_lineage():
    """
    Reads in the manifest.json file and extracts upstream tables
    and affected models 
    """

    # Loads in the manifest.json file 
    with open("my_dbt_project/target/manifest.json") as file:
        manifest = json.load(file)

    # 