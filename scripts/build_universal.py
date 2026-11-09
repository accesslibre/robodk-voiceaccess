"""Build real Intel/ARM slices, merge them, and sign the universal deliverables."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
from build_common import ROOT, ADDIN, VERSION, QT_VERSION, DOCK_LIBRARY, NATIVE_LIBRARY, require_macos

require_macos()
architectures = ("x86_64", "arm64")
paths = (Path("_dock") / DOCK_LIBRARY, Path("_dock") / NATIVE_LIBRARY,
         Path("_native/VoiceAccess.app/Contents/MacOS/VoiceAccess"))
staging = ROOT / "build/universal"
for architecture in architectures:
    environment = dict(os.environ, VOICEACCESS_ARCH=architecture)
    for script in ("build_voiceaccess.py", "build_dock.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / script)], env=environment, check=True)
    for path in paths:
        actual = subprocess.check_output(["lipo", str(ADDIN / path), "-archs"], text=True).strip()
        if actual != architecture:
            raise RuntimeError(f"Expected {architecture} slice for {path}, found {actual}")
        destination = staging / architecture / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ADDIN / path, destination)

for path in paths:
    merged = staging / path.name
    subprocess.run(["lipo", "-create", *[str(staging / arch / path) for arch in architectures],
                    "-output", str(merged)], check=True)
    subprocess.run(["lipo", str(merged), "-verify_arch", *architectures], check=True)
    merged.replace(ADDIN / path)
    subprocess.run(["codesign", "--force", "--sign", "-", str(ADDIN / path)], check=True)
subprocess.run(["codesign", "--force", "--sign", "-", str(ADDIN / "_native/VoiceAccess.app")], check=True)
(ADDIN / "_dock/ENABLED").write_text(f"VoiceAccess {VERSION}: macOS universal x86_64 arm64, Qt {QT_VERSION}\n")
