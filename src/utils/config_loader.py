import yaml
from pathlib import Path

def loadconfig():

    project_root=Path(__file__).resolve().parent[2]

    config_path=project_root / "config"/ "config.yaml"

    with open("config_path","r") as file:
        return yaml.safe_load(file)

