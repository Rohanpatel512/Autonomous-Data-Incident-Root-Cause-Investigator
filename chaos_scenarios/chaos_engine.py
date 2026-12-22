import json 
import subprocess
import os 
from pathlib import Path
from agents.state import IncidentState

PROJECT_ROOT = Path(__file__).resolve().parent.parent

class ChaosEngine:

    def __init__(self, scenario_path=PROJECT_ROOT / "chaos_scenarios" / "scenarios.json", dbt_project_path=PROJECT_ROOT / "my_dbt_project"):
        self.scenario_path = scenario_path
        self.dbt_project_path = dbt_project_path


    def inject_bug(self, scenario_id):
        """
        Injects a selected bug scenario into the SQL database.

        args:
            - scenario_id (int): Scenario/bug to be injected.
        """

        with open(self.scenario_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        scenario_type = data[scenario_id - 1]["type"]
        scenario_payload = data[scenario_id - 1]["payload"]

        commit_message = ""
        target_file = ""

        if scenario_type == "code":
            commit_message = data[scenario_id - 1]["commit_message"]
            target_file = data[scenario_id - 1]["target_file"]

        return self._trigger_db_build(scenario_type, scenario_payload, target_file, commit_message)

    def _extract_error_details(self):
        """
        Extracts error details from the dbt build logs.
        """

        

        

    def _trigger_db_build(self, scenario_type, scenario_payload, target_file, commit_message):
        """
        Triggers the scenario/bug based of type of error.

        args:
            scenario_type (str): The type of scenario (either db or code)
            scenario_payload (str): SQL code being executed.
            target_file (str): Path of the file being commited after change.
            commit_message (str): Commit message when pushing to repo.
        """

        if scenario_type == "db":
            result = subprocess.run(
                ["docker", "exec", "incident_investigator_db", "psql", "-U",  "admin", "-d", "warehouse", "-c", scenario_payload]
            )

        elif scenario_type == "code":
            model_path = Path(self.dbt_project_path) / target_file
            # Overwrite the daily_revenue.sql file with new code
            with open(model_path, "w", encoding="utf-8") as file:
                file.write(scenario_payload) 

            subprocess.run(["git", "add", str(model_path)], cwd=self.dbt_project_path, check=True)
            subprocess.run(["git", "commit", "-m", commit_message], cwd=self.dbt_project_path, check=True)

        result = subprocess.run(
            ["dbt", "build"],
            cwd=self.dbt_project_path,
            capture_output=True,
            text=True 
        )

        return result
    

    def cleanup_bug(self, scenario_id: int):
        """
        Reverts a previously injected bug scenario and rebuilds dbt to restore a clean state.

        args:
            - scenario_id (int): Scenario/bug to be cleaned up.
        """
        with open(self.scenario_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        scenario = data[scenario_id - 1]
        scenario_type = scenario["type"]
        cleanup_payload = scenario["cleanup"]

        if scenario_type == "db":
            subprocess.run(
                ["docker", "exec", "incident_investigator_db", "psql", "-U", "admin", "-d", "warehouse", "-c", cleanup_payload],
                check=True
            )

        elif scenario_type == "code":
            subprocess.run(
                cleanup_payload.split(),
                cwd=self.dbt_project_path,
                check=True
            )

        return subprocess.run(
            ["dbt", "build"],
            cwd=self.dbt_project_path,
            capture_output=True,
            text=True
        )


