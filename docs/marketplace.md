# Marketplace submission draft

Prepared for review. This listing and the 0.4.3 package have not been published.

## Listing fields

- **Name:** VoiceAccess (unofficial)
- **Publisher:** mugiwarafx
- **Author:** mugiwarafx
- **Version:** 0.4.3 preview
- **Unique identifier:** com.robodk.voiceaccess
- **Revision:** 3
- **Keywords:** accessibility, VoiceOver, screen reader, macOS, station navigation, simulation narration
- **Category:** Application / accessibility
- **Summary:** Explore RoboDK stations with an accessible tree, spoken item details, and simulation narration on macOS.
- **License:** MIT for original code; bundled RoboDK components retain their licenses.
- **Source:** https://github.com/mugiwarafx/robodk-voiceaccess
- **Contact:** accessibility@robodk.com
- **Issue tracker:** https://github.com/mugiwarafx/robodk-voiceaccess/issues
- **Icon:** `VoiceAccess/icon.svg`
- **Screenshot:** `docs/assets/voiceaccess-sidebar.png`
- **Screenshot alt text:** VoiceAccess sidebar with an accessible station tree, selected program details, speech preferences, and simulation controls.
- **Download candidate:** `dist/VoiceAccess-0.4.3-macos-universal.rdkp`

## Description

VoiceAccess adds a keyboard-accessible sidebar for exploring RoboDK stations
and following simulations. Read item names, request full details, search the
station tree, and hear progress as a simulator program runs.

The panel uses native macOS accessibility controls. With VoiceOver enabled,
announcements use VoiceOver's own voice and settings. An optional local macOS
voice is available when VoiceOver is off. English, Spanish, and Catalan are
supported, following RoboDK's interface language.

Open the panel from the VA toolbar icon, VoiceAccess menu, item context menu,
or Command+Option+V. Navigate with Command+Up/Down, expand or collapse with
Command+Right/Left, and use Read details for the selected item's full description.

Disabling VoiceAccess, closing its dock, or selecting Back to RoboDK stops
currently running simulator programs and suspends narration and selection
following. Re-enabling it does not restart playback. Use Silence to quiet
narration without disabling the panel.

VoiceAccess is an independent, unofficial project. It is not affiliated with,
endorsed by, or supported by RoboDK. It supplements RoboDK's accessibility;
it does not make every RoboDK menu, dialog, or 3D interaction screen-reader
accessible. Voice commands and full spatial scene descriptions are not implemented.
It does not connect to or control physical robots.

## Compatibility and installation

Requires macOS 13 or later and RoboDK with its Add-in Manager enabled. The
universal package contains real x86_64 and arm64 binaries. The embedded dock
requires a host with matching architecture and Qt 6.10.1. Runtime integration
has been tested with RoboDK 6.0.6.26900 on Intel; native ARM execution and
VoiceOver interaction on Apple Silicon have not been validated.

Install the `.rdkp` through RoboDK's Add-in Manager and enable VoiceAccess.
Open a simulator station, enable VoiceOver if desired, and select VA.
No microphone, cloud account, or API key is required. Builds are ad-hoc signed,
not notarized; report macOS installation warnings with the OS and RoboDK versions.
Windows/NVDA and Linux/Orca are future work.

## Technical notes for review

The inspected RoboDK 6.0.6.26900 executable is Intel-only. Running that build on
Apple Silicon requires Rosetta and uses the package's Intel dock slice.
RoboDK [6.1.0 introduced native Apple Silicon support](https://robodk.com/whatsnew).
A native ARM host needs matching ARM Qt 6.10.1 libraries; that configuration
has not been tested here. The universal package handles both process
architectures without a CPU-based installation block. The standalone companion
communicates through the local API and can run independently of the host's CPU
architecture. See `RELEASE-INSTALL.md` in the review bundle for installation and
the verification scope.

## Release notes

0.4.3 adds universal macOS binaries, reproducible per-architecture builds and
package checks, and keeps optional SDK import warnings out of the JSON protocol.
It retains the 0.4.2 station navigation and simulation narration features.

Before submission, the owner should review the listing and package. Native ARM
runtime validation remains a stated limitation. No marketplace submission has
been made.
