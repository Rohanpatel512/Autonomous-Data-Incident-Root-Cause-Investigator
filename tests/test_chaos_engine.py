from chaos_scenarios.chaos_engine import ChaosEngine 
from agents.graph import multi_agent_graph

engine = ChaosEngine()

if __name__ == "__main__":

    print("Injecting bug...")
    result = engine.inject_bug(1)
    print("Exit Code:", result.returncode)
    print("Logs:\n", result.stdout)

    multi_agent_graph.run(incident_state=None)


    print("--- CLEANING UP ---")
    clean_result = engine.cleanup_bug(1)
    print("Cleanup Exit Code:", clean_result.returncode)