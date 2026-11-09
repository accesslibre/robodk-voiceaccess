"""SDK diagnostics must not enter the worker's JSON-lines output channel."""

from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
worker = subprocess.run(
    [sys.executable, "-c", "import runpy; runpy.run_path('VoiceAccess/_voiceaccess/bridge.py', run_name='import_check')"],
    cwd=root, capture_output=True, text=True, check=True,
)
assert not worker.stdout, repr(worker.stdout)
print("BRIDGE_IMPORT_STDOUT_CLEAN")
