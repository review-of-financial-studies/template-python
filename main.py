import runpy
from pathlib import Path

dirs = [
    "data",
    "data/raw",
    "data/analysis",
    "results",
    "results/figures",
    "results/tables",
]

for dir in dirs:
    Path(dir).mkdir(parents=True, exist_ok=True)

runpy.run_path("code/download_raw_data.py")
runpy.run_path("code/create_analysis_data.py")
runpy.run_path("code/analyze_data.py")
