import subprocess
import sys

def run_script(script_name, args=None):
    command = [sys.executable, f"scripts/{script_name}"]
    if args:
        command.extend(args)

    print(f"\nRunning {script_name}...")
    result = subprocess.run(command)

    if result.returncode != 0:
        print(f"Error running {script_name}")
        sys.exit(1)


if __name__ == "__main__":
    print("Starting Clara Automation Pipeline...\n")

    run_script("extract_demo.py")
    run_script("generate_agent.py", ["v1"])
    run_script("extract_onboarding.py")
    run_script("generate_agent.py", ["v2"])
    run_script("generate_diff.py")

    print("\nPipeline completed successfully.")