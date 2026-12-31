import os, sys, json, subprocess
try:
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "install.py")).read())
except Exception:
    pass
print("[node] loaded")
