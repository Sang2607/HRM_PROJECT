import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent

API_PATH = PROJECT_ROOT / "HRM_API"
WEB_PATH = PROJECT_ROOT / "HRM_Web"


def run_project():

    print("====================================")
    print("       START HRM PROJECT")
    print("====================================")

    print("\n[1] Starting HRM API...")

    api_process = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "main:app",
            "--reload"
        ],
        cwd=API_PATH
    )

    print("[2] Starting HRM Web...")

    web_process = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "streamlit",
            "run",
            "main.py"
        ],
        cwd=WEB_PATH
    )

    print("\n====================================")
    print("       HRM PROJECT STARTED")
    print("====================================")
    print("API : http://127.0.0.1:8000")
    print("Docs: http://127.0.0.1:8000/docs")
    print("Web : http://localhost:8501")
    print("====================================")

    try:
        api_process.wait()
        web_process.wait()

    except KeyboardInterrupt:

        print("\nStopping HRM Project...")

        api_process.terminate()
        web_process.terminate()


if __name__ == "__main__":
    run_project()