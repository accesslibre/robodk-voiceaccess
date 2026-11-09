"""Prepare a local Marketplace review bundle; never send or publish anything."""

import hashlib
from pathlib import Path
import shutil
import zipfile
from build_common import ROOT, VERSION

package = ROOT / "dist" / f"VoiceAccess-{VERSION}-macos-universal.rdkp"
destination = ROOT / "dist/marketplace"
destination.mkdir(parents=True, exist_ok=True)
shutil.copy2(package, destination / package.name)
digest = hashlib.sha256(package.read_bytes()).hexdigest()
checksum = f"{digest}  {package.name}\n"
package.with_suffix(package.suffix + ".sha256").write_text(checksum)
(destination / (package.name + ".sha256")).write_text(checksum)
listing = (ROOT / "docs/marketplace.md").read_text()
listing = listing.replace("VoiceAccess/icon.svg", "icon.svg").replace("docs/assets/voiceaccess-sidebar.png", "voiceaccess-sidebar.png")
listing = listing.replace(f"dist/{package.name}", package.name)
(destination / "README.md").write_text(listing)
shutil.copy2(ROOT / "docs" / f"release-{VERSION}.md", destination / "RELEASE-INSTALL.md")
shutil.copy2(ROOT / "docs/assets/voiceaccess-sidebar.png", destination / "voiceaccess-sidebar.png")
with zipfile.ZipFile(package) as archive:
    for name, member in (("manifest.xml", "VoiceAccess/manifest.xml"),
                         ("core_properties.xml", "VoiceAccess/core_properties.xml"),
                         ("icon.svg", "icon.svg")):
        (destination / name).write_bytes(archive.read(member))
bundle = ROOT / "dist" / f"VoiceAccess-{VERSION}-marketplace-review.zip"
members = ("README.md", "RELEASE-INSTALL.md", "manifest.xml", "core_properties.xml",
           "icon.svg", "voiceaccess-sidebar.png", package.name, package.name + ".sha256")
with zipfile.ZipFile(bundle, "w", compression=zipfile.ZIP_DEFLATED) as archive:
    for name in members:
        archive.write(destination / name, name)
bundle.with_suffix(".zip.sha256").write_text(f"{hashlib.sha256(bundle.read_bytes()).hexdigest()}  {bundle.name}\n")
print(bundle)
