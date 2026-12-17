import os, sys, shutil, subprocess

print("Python:", sys.version.split()[0])
git = shutil.which("git")
print("Git:", subprocess.run(["git", "--version"], capture_output=True, text=True).stdout.strip() if git else "not found")
print("Venv active:", "yes" if sys.prefix != sys.base_prefix else "no")
try:
    import numpy
    print("numpy:", numpy.__version__)
except ImportError:
    print("numpy: not installed")
print("OPENAI_API_KEY set:", "yes" if os.getenv("OPENAI_API_KEY") else "no")
