from chaos_scenarios.chaos_engine import ChaosEngine 

engine = ChaosEngine()

if __name__ == "__main__":

    print("Injecting bug...")
    result = engine.inject_bug(1)
    print("Exit Code:", result.returncode)
    print("Logs:\n", result.stdout)

    print("--- CLEANING UP ---")
    clean_result = engine.cleanup_bug(1)
    print("Cleanup Exit Code:", clean_result.returncode)