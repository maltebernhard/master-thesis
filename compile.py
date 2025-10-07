import sys
import os
import subprocess

# ======================================================

def remove_dir(path):
    for f in os.listdir(path):
        file_path = os.path.join(path, f)
        if os.path.isfile(file_path):
            os.remove(file_path)
        elif os.path.isdir(file_path):
            remove_dir(file_path)
    os.rmdir(path)

# ======================================================

# Windows-compatible commands
commands = [
    # Use Python's os.makedirs instead of mkdir -p
    None,  # Will be handled separately
    ["echo", "run 1"],
    ["pdflatex", "-output-directory=./Compiled", "thesis.tex"],
    ["echo", "bibtex"],
    ["bibtex", "./Compiled/thesis.aux"],
    ["echo", "run 2"],
    ["pdflatex", "-output-directory=./Compiled", "thesis.tex"],
    ["echo", "run 3"],
    ["pdflatex", "-output-directory=./Compiled", "thesis.tex"],
    ["echo", "done :)"]
]

log_files = [
    None,
    None,
    "./Compiled/pdflatex_run1.log",
    None,
    "./Compiled/bibtex.log",
    None,
    "./Compiled/pdflatex_run2.log",
    None,
    "./Compiled/pdflatex_run3.log",
    None
]

try:
    # Create directory first (Windows compatible)
    os.makedirs("./Compiled", exist_ok=True)
    
    for i, (cmd, log) in enumerate(zip(commands, log_files)):
        if cmd is None:  # Skip the mkdir command
            continue
            
        if log:
            with open(log, "w") as logfile:
                if cmd[0] == "echo":
                    # Handle echo command for Windows
                    proc = subprocess.Popen(cmd, stdout=logfile, stderr=subprocess.STDOUT, shell=True)
                else:
                    proc = subprocess.Popen(cmd, stdout=logfile, stderr=subprocess.STDOUT)
        else:
            if cmd[0] == "echo":
                # Handle echo command for Windows
                proc = subprocess.Popen(cmd, shell=True)
            else:
                proc = subprocess.Popen(cmd)
        proc.wait()
        
    print("Done. Cleaning up...")
    for f in os.listdir("Compiled"):
        if f.endswith(".log"):
            os.remove(os.path.join("Compiled", f))
            
except KeyboardInterrupt:
    sys.stdout.flush()
    print("Compilation interrupted by user. Cleaning up...")
except FileNotFoundError as e:
    print(f"Command not found. Please ensure LaTeX is installed and in PATH: {e}")
    print("Install MiKTeX or TeX Live for Windows.")
except Exception as e:
    print(f"Compilation failed: {e}")
finally:
    if os.path.exists("Compiled"):
        for f in os.listdir("Compiled"):
            file_path = os.path.join("Compiled", f)
            if os.path.isfile(file_path) and not f.endswith(".pdf") and not f.endswith(".log"):
                os.remove(file_path)
            elif os.path.isdir(file_path):
                remove_dir(file_path)