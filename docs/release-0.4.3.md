# VoiceAccess 0.4.3 preview — local release candidate

This release candidate has not been published or submitted to the Marketplace.

Revision 3 identifies mugiwarafx as the publisher and author, with
accessibility@robodk.com as the contact. This is a metadata and documentation repackage; the universal native
binaries are unchanged from revision 1. The identifier and existing repository
URLs are unchanged. Original and third-party copyright notices are preserved.

## Changes

- Universal macOS binaries: x86_64 and arm64 slices for the dock, Swift library,
  and standalone companion. macOS chooses the appropriate slice automatically.
- Separate per-architecture build directories and validation of the packaged
  binaries, signatures, minimum OS, and portable dependency paths.
- Optional SDK import diagnostics use stderr, preserving the JSON-lines protocol
  when Python has no Tk/PySide GUI bindings.
- Source, documentation, and website URLs included in add-in metadata.

## Install

1. Use `VoiceAccess-0.4.3-macos-universal.rdkp` and verify its SHA-256 against the
   accompanying `.sha256` file.
   When upgrading an existing installation, save your work and restart RoboDK
   before using the updated native panel; native modules remain loaded for the
   lifetime of the host process.
2. In RoboDK's Add-in Manager, install the package and enable VoiceAccess.
3. Open a simulator station. Select VA or VoiceAccess → Open VoiceAccess.
4. Use Command+Up/Down to navigate; Command+Left/Right to collapse/expand.
   Enable VoiceOver for screen-reader output, or use the optional local voice.

The embedded dock needs Qt 6.10.1 matching the RoboDK host process. macOS 13 or
later is required. Intel RoboDK uses the x86_64 slice, including under Rosetta on
Apple Silicon. A native ARM RoboDK host uses the arm64 slice. RoboDK 6.1.0
introduced native Apple Silicon support; that runtime configuration is untested
in this release preparation. The companion communicates via the local API and
can run independently of the RoboDK host's architecture.

The binaries are ad-hoc signed, not notarized. The package does not include Qt,
RoboDK itself, robot models, a cloud service, or third-party Python requirements.

## Verification scope

Built on an Intel Mac using the macOS SDK and universal Qt 6.10.1. Both
architectures were compiled and statically checked. Package verification checks
OPC relationships, assets, license notices, executable permissions, native
architectures, signatures, minimum macOS target, and absence of developer paths.
API-independent tests cover accessibility rows, navigation, speech queues,
deactivation, routing, toolbar state, and clean worker protocol output.

Runtime integration uses a disposable RoboDK 6.0.6.26900 / Qt 6.10.1 Intel
simulator. It exercises station reading, program narration, standalone IPC,
native dock embedding and resizing, and stopping simulation when VA is disabled.
No user's working station or physical robot is used.

ARM execution, ARM host integration, and manual VoiceOver interaction on Apple
Silicon have not been validated. Cross-compilation does not establish runtime
compatibility. Windows/NVDA and Linux/Orca remain future work.
