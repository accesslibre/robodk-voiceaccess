"""Inspect the actual packaged native slices, signatures, and portable linkage."""

from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_common import VERSION, DOCK_LIBRARY, NATIVE_LIBRARY
from verify_package import verify

package = Path(sys.argv[1])
verify(package)
with tempfile.TemporaryDirectory(prefix="voiceaccess-package-") as directory:
    with zipfile.ZipFile(package) as archive:
        archive.extractall(directory)
    root = Path(directory) / "VoiceAccess"
    for path in (root / "_dock" / DOCK_LIBRARY, root / "_dock" / NATIVE_LIBRARY,
                 root / "_native/VoiceAccess.app/Contents/MacOS/VoiceAccess"):
        subprocess.run(["lipo", str(path), "-verify_arch", "x86_64", "arm64"], check=True)
        subprocess.run(["codesign", "--verify", "--strict", str(path)], check=True)
        for arch in ("x86_64", "arm64"):
            linkage = subprocess.check_output(["otool", "-arch", arch, "-L", str(path)], text=True)
            commands = subprocess.check_output(["otool", "-arch", arch, "-l", str(path)], text=True)
            assert "/Users/" not in linkage + commands, path
            assert "minos 13.0" in commands, path
    subprocess.run(["codesign", "--verify", "--deep", "--strict",
                    str(root / "_native/VoiceAccess.app")], check=True)
print("UNIVERSAL_PACKAGE_CHECKS_PASSED")
