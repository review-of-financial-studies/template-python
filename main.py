import ast
import sys
import traceback
import warnings
from pathlib import Path

dirs = [
    "data",
    "data/raw",
    "data/analysis",
    "results",
    "results/figures",
    "results/log",
    "results/tables",
]

for dir in dirs:
    Path(dir).mkdir(parents=True, exist_ok=True)


def run_script(path):
    """Run a script statement by statement, echoing each statement before it runs."""
    source = Path(path).read_text()
    namespace = {"__name__": "__main__", "__file__": path}
    for node in ast.parse(source, filename=path).body:
        lines = ast.get_source_segment(source, node, padded=True).splitlines()
        print()
        print(
            "\n".join(["> " + lines[0]] + ["+ " + line for line in lines[1:]])
        )
        if isinstance(node, ast.Expr):
            value = eval(
                compile(ast.Expression(node.value), path, "eval"), namespace
            )
            if value is not None:
                print(repr(value))
        else:
            exec(compile(ast.Module([node], []), path, "exec"), namespace)


def show_warning(message, category, filename, lineno, file=None, line=None):
    print(f"{category.__name__}: {message}", file=sys.stderr)


warnings.showwarning = show_warning

with open("results/log/main.txt", "w") as log_file:
    sys.stdout = sys.stderr = log_file
    try:
        run_script("code/download_raw_data.py")
        run_script("code/create_analysis_data.py")
        run_script("code/analyze_data.py")
    except Exception:
        traceback.print_exc()
        raise
    finally:
        sys.stdout, sys.stderr = sys.__stdout__, sys.__stderr__
