# What's new?

This page summarizes the most notable changes in the LinuxTrack X-IR software.

## LinuxTrack X-IR v3.0.1 - macOS support and Wine fixes (2026)

### Documentation
New [6DOF tuning](sixdof_tuning) help page for three-point Cap and Clip users and OpenTrack migrants: head-center (neck) pan tuning vs **translation/rotation alignment** on the System tab, Cap slider reference, and Pose map guidance. Model Setup, Tracking Setup, System, and Welcome pages cross-link to it; help TOC lists **6DOF tuning** after Model Setup.

### macOS
Merged PR #8 from wilmai: native IOUSBHost backend, USB transport split, and a native TrackIR extractor including TIR5V2 and TIR5V3 support.

### Wine / launchers
The tracking master no longer shuts down when the last game client disconnects; matches TrackIR behavior and keeps the camera up across mission restarts (e.g. Assetto Corsa, Content Manager).

### Wine / DCS — lean alignment
Alignment updates reach the MinGW NPClient even when profile axes are not ready yet, and control messages are no longer dropped behind a partial pose write, so **Disable translation/rotation alignment** changes in-game lean.

## LinuxTrack X-IR v3.0.0 - Embedded Profile curves (2026)

### Tracking setup
Axis curves are embedded in the Tracking setup tab (no separate Detailed Axes window). The slim header keeps **Tracking rate**, **Common smoothing**, and Copy / Restore / Save. Per-axis **Enable** and **Invert** live on each curve page with Sensitivity, Smoothing, Limits, and the point editor.

### Pose maps sidebar
**Pose maps** (Look, Lean, Raise/Roll) sit in a vertical column beside the curve editor to save vertical space. Live pose remains collapsible. Pan / head-center tuning stays on the Model Setup tab. The Profile tab scrolls on short displays.

### Local security
The tracker socket accepts only the same user. Profile titles that contain a newline are rejected, and the install path is read only from a `Prefix` line. Firmware names such as `..` are not extracted. TrackIR and PS3 Eye device nodes are no longer world-writable; the logged-in desktop user still receives access, and the permission dialog still adds `plugdev`, `input`, etc.

## LinuxTrack X-IR v2.2.1 - New custom skins (2026)</h2>

### New custom skins

New json driven Theme access on the System Tab

### WOW64 firmware install failure

The firmware wizard no longer forces a 32-bit Wine prefix, and TIR5V2 (131d:0158) will accept tir5.fw as well as tir5v2.fw.gz.

## LinuxTrack X-IR v2.2.0 - OpenTrack UDP and Controller Hotkeys (2026)

### OpenTrack / FreeTrack UDP Bridge

New `ltr_udp` tool and Advanced-tab controls send head tracking over UDP in OpenTrack or FreeTrack format (default `127.0.0.1:4242`). Useful for games such as X4 Foundations that wait for an OpenTrack connection. See [Advanced Tab](advanced_tab).

**Credits:** Thanks to **Mike Becker** ([uap-universe](https://gitlab.com/uap-universe)) for contributing the OpenTrack / FreeTrack UDP integration (GitLab #62 / !12), based on **StarTuz**'s [linuxtrack-Qt6-Wayland](https://github.com/StarTuz/linuxtrack-Qt6-Wayland) `ltr_udp` work.

### Controller / HOTAS Global Hotkeys

Pause/Resume and Recenter in the **Tracking window** can be bound to a keyboard key or a joystick/HOTAS button via host evdev (no AntimicroX). Labels use short names (for example `PS4 A`); hover for the full device name. Bindings stay saved if the controller is unplugged and become active again when it is reconnected. Your user typically needs membership in the `input` group. See [Starting the tracking](dev_setup#starting-the-tracking-for-the-first-time) and the [Gaming Tab](gaming_tab) notes.

## LinuxTrack X-IR v2.1.0 - Tracking Setup and Detailed Axes (2026)

### Detailed Axes Setup

Redesigned dialog with live **Pose maps** (Look, Lean, Raise/Roll), mapper-style guide rings, live dead-zone overlay, and a resizable axis response graph with coordinate grid and pan tuning.

### Tracking Setup

New **Restore axis defaults** and **Save as axis defaults** buttons use a separate axis baseline (distinct from the Default profile for new games).

## System tab Appearance skins (2026)

The **System** tab includes an **Appearance** section to select GUI skins:

- **System (native)** (default) or sparse **Default** (palette-aware Fusion tweaks)
- Demo themes: **Apache cockpit**, **F-35 glass**, and **X-wing cockpit**
- **Preview** / **Apply** / **Cancel**, plus **Open Skins Folder** (`~/.config/linuxtrack/skins/`) with a seeded README and copy-to-customize demos

See [System Information](misc).

## System tab troubleshooting (2026)

- **Video_on Delay Timing** and **Reset USB device before starting tracking** moved to the **System** tab under **Troubleshooting** (no longer on Device Setup).
- **Reset USB device before starting tracking** is opt-in (unchecked by default) for TrackIR units that stay dark after Start or log repeated **"Data receive request timed out"** messages (GitLab issue #51, especially TrackIR 5 v2).
- In-app help and wiki screenshots updated. See [System Information](System.md) and [Tracker Setup](dev_setup.md).

## LinuxTrack X-IR v2.0.1 - Webcam, Face Tracking, and AppImage (2026)

### Webcam and face tracking

Fixed webcam driver loading in the AppImage when a native `/opt` install is also present. Fixed **Webcam Face Tracker** startup after the CMake migration (face-track mode now loads `libwc` correctly). Improved System tab hints for webcam/face-track setup.

### AppImage

v2.0.1 AppImage uses the **type2 runtime** (FUSE3-friendly; no host libfuse2 required). Extract-and-run works on distros such as Arch/CachyOS without FUSE2. Re-download the release asset if you obtained an earlier v2.0.1 build before the webcam/face-track fixes.

See [Device Setup](Device-Setup.md) for **`<camera> face tracker`** vs plain **Webcam**, and the **Face** model requirement.

## LinuxTrack X-IR v2.0.0 - Native Wine bridge

### Major release

Version 2.0.0 marks a new architecture: native Wine bridge (MinGW PE payloads), Qt6 with CMake, and MinGW-w64 at build time. Wine prefixes (32-bit or 64-bit) are installed via native file copy (no NSIS installer). This is a major step beyond the 0.99.x line and reflects a different approach to building and deploying the Wine bridge on Linux.

### AppImage + Flatpak

The AppImage GUI now detects Flatpak Steam and Lutris reliably: host `flatpak` is invoked with a sanitized environment (AppImage `LD_LIBRARY_PATH` no longer breaks the CLI), and standard `~/.var/app/...` data paths are checked before requiring `flatpak list`. Ported from the main-branch 1.0.2 fix (GitLab #56).

## LinuxTrack X-IR v0.99.27 - Build System Reliability &amp; Cross-Distribution Compatibility

### Build System &amp; Compatibility

Enhanced cross-distribution support with improved compatibility for Fedora 42, Debian 12, Arch Linux, and other distributions. Properly implemented minimal build philosophy where optional components gracefully disable instead of failing. Added full DESTDIR support for staging installations in packaging systems. Fixed compatibility issues with glibc 2.38+ functions.

### Critical Bug Fixes

Fixed 32-bit liblinuxtrack library build and installation issues for Wine bridge. Restored slave process spawning in client mode, fixing tracking data communication in Wine bridge. Resolved undefined symbol errors and library path lookup issues in X-Plane plugin. Fixed memory parsing and build components display in System Tab to show actual values.

### User Experience Improvements

Eliminated redundant password prompts in TrackIR permission dialog. Added comprehensive documentation for Qt5 tools PATH fixes across distributions. Improved error messages and installation verification throughout the application.

## LinuxTrack X-IR v0.99.26 - Comprehensive Help System Overhaul &amp; AntiMicroX Integration (December 2024)

### Complete Help System Modernization

Completely overhauled the Qt help system with comprehensive documentation updates. All help files now feature proper image alignment, consistent formatting, and enhanced readability across all supported platforms.

### New Help Pages

Added several new help pages including TrackIR Permissions setup guide, comprehensive Gaming Tab documentation, and detailed AntiMicroX integration instructions. The help system now provides step-by-step guidance for all major features.

### AntiMicroX Integration Documentation

Added comprehensive documentation for using LinuxTrack with AntiMicroX to enable head tracking in games that don't natively support TrackIR. Includes detailed setup instructions, axis mapping guides, and real-world gaming examples like Jane's Longbow 2 and MechWarrior 2.

### Enhanced Gaming Tab Documentation

Created detailed documentation for the Gaming Tab interface, covering prerequisites, platform installation, testing workflows, and server configuration. The documentation includes visual guides and troubleshooting information.

### TrackIR Permission Setup Guide

Added a dedicated help page for TrackIR permission setup on Linux systems, including udev rules installation, user group configuration, and troubleshooting steps for common permission issues.

### Image Formatting Improvements

Fixed image alignment and text flow issues throughout the help system. All images now use consistent table-based formatting that works properly with Qt help systems, ensuring optimal display across different platforms.

### Cross-Reference Integration

Enhanced help navigation with improved cross-references between related topics, making it easier for users to find relevant information and follow complete setup workflows.

## LinuxTrack X-IR v0.99.25 - Arch Linux Wine32 Alternative Sources &amp; Enhanced Wine Integration (September 2025)

### Alternative MFC42.dll Sources for Arch Linux

Added VS6SP6.EXE and VC6RedistSetup_deu.exe as alternative download sources for users on Arch Linux without wine32. The system automatically selects the appropriate extraction method (cabextract vs Wine installer) and verifies downloads with SHA256 checksums for security.

### Enhanced Wine Integration

Fixed critical Lutris Wine path resolution issues and improved Wine version detection. The system now properly handles absolute vs relative Wine paths and supports various Wine runner patterns including lutris-GE-Proton8-15-x86_64 and wine-ge-8-26-x86_64.

### Automatic Installation Process

Streamlined the installation experience with automatic post-installation steps. The system now handles library path configuration, desktop file installation, and cache updates automatically during 'sudo make install'.

### Professional User Interface

Cleaned up Wine bridge application titles by removing version numbers, providing a more professional appearance. Enhanced error messages and troubleshooting information for better user experience.

### Critical Bug Fixes

Fixed missing mfc42.dll symlink creation in winebridge installer and resolved Wine path doubling issues in Lutris integration. Improved NPTest architecture identification and library loading issues.

## LinuxTrack X-IR v0.99.24 - Cross-Distribution Compatibility &amp; Wine Bridge Improvements (2025)

### Complete Cross-Distribution Support

Added comprehensive support for Fedora, Nobara Linux, and other RPM-based distributions. The Wine development setup now automatically detects and configures the correct packages for Fedora/Nobara, eliminating manual package resolution issues.

### Flatpak Gaming Platform Integration

Implemented full Flatpak support for Steam and Lutris installations. The application now automatically detects and integrates with Flatpak-managed gaming platforms, providing seamless Wine Bridge installation for Flatpak games.

### AppImage Builder Modernization

Completely redesigned the AppImage building process with modular architecture, deterministic builds, and enhanced cross-distribution compatibility. The new system provides better portability and more reliable deployments.

### Enhanced Wine Bridge Detection

Improved winetricks and Wine bridge detection with Flatpak sandbox support. The system now properly detects winetricks in sandboxed environments and provides robust fallback mechanisms for various installation scenarios.

### Critical Bug Fixes

Resolved critical Debian build issues caused by global -m32 compilation flags. Fixed FreeTrack tester selection logic and improved error handling throughout the Wine bridge functionality.

## LinuxTrack X-IR v0.99.23 - Modular AppImage Builder v2 and Help System Fix (2025)

### AppImage Builder v2

New modular, configuration-driven pipeline under `scripts/appimage/v2/` with build → bundle → wine_bridge → optimize → validate → package workflow. Self-contained Qt with bundled libraries and explicit `QT_SQL_DRIVER_PATH` ensures Help system works without host Qt dependencies.

### Validation System

Added comprehensive validation step with ldd audit, Qt plugin checks, and rpath harmonization. AppRun sets proper plugin/search paths and prefers XCB rendering.

### Critical Bug Fixes

Fixed Help System issues by bundling missing SQLite driver inside AppImage, ensuring QtHelp loads correctly across different Linux distributions.

## LinuxTrack X-IR v0.99.22 - Gaming Platform Integration &amp; Automatic Tracking (2025)

### Complete Gaming Platform Integration

Comprehensive Steam Proton and Lutris support with modern UI design featuring dedicated Gaming and System tabs. Enhanced user experience with prerequisite gating, grouped installers, and testing workflow improvements.

### Modern UI Design

Reorganized interface with Gaming Tab for all gaming-related functionality and System Tab for comprehensive system information display. Added visual polish with icons, tooltips, and accessibility features.

### Enhanced User Experience

Implemented prerequisite gating (TrackIR firmware + MFC42), grouped installer buttons, Advanced menu, and testing workflow improvements. Added comprehensive error handling with detailed logging and professional-grade error reporting.

### Technical Improvements

Optimized builds using all CPU cores with `-j$(nproc)`, ccache integration for 70-90% faster future builds, and CPU-specific optimizations. Complete Wine suite installation approach with enhanced documentation and community attribution.

## LinuxTrack X-IR v0.99.21 - Qt5 Modernization (2025)

### Qt4 to Qt5 Migration

Complete modernization of the GUI framework from Qt4 to Qt5, ensuring compatibility with current Linux distributions and modern development practices.

### Wine-based Windows Support

Enhanced Wine integration using winegcc for generating Wine-compatible binaries. This approach provides better compatibility than cross-compilation methods.

### Modern Build System

Updated autotools and added CMake support for more flexible build configurations and better integration with modern development workflows.

### Enhanced Security Features

Enabled modern security features by default including Position Independent Executables (PIE), stack protector, and fortify source for improved security.

## Linuxtrack 0.99.10 (Original)

### SDK overhaul

The SDK was overhauled to make it more programmer friendly; Linuxtrack GUI now contains SDK documentation and also two example programs are provided to make Linuxtrack's deployment easier. Another change is addition of "advanced" interface, allowing you to use Linuxtrack as a data source for your own "computer vision" applications.
### Model visualization

Each model type has its own distinct signature picture now, that should prevent problems caused by a wrong model selection.
## Linuxtrack 0.99.8 (Original)

### SmartNav3 support

SmartNav3 support was added; it is still in an early phase, but it should be stable.
## Linuxtrack 0.99.6 (Original)

### FreeTrack Client for Wine

FreeTrack client was added to Wine bridge, allowing games using this interface to utilize Linuxtrack.
## Linuxtrack 0.99.3 (Original)

### Versioning change

I decided to change the versioning scheme - instead of 1.0 beta3 to 0.99.3. Hopefully it will make
packaging a little bit easier.
### New Mac OS X package

After a long pause, caused by deep changes throughout the code and followed by a sudden departure
of my good old Mac Mini, I've created new Mac OS X package.
Please note, that I had to discontinue
support for Mac OS X 10.4 Tiger and 10.5 Leopard, along with Power PC platform - the new packages will
be targeted towards Mac OS X 10.6 Snow Leopard and up.
### Improved 3D preview

The 3D preview model has been reworked - the cockpit should look much better now and also the
sky sphere should add a bit to the impression. Also the new visualization is much less resource
hungry and should run well on low power devices (Atom powered netbooks, ...).
### X-Plane plug-in cooperates with Pilot View

X-Plane plug-in now cooperates with Sandy Barbour's Pilot View plug-in. Please reinstall the X-Plane
plug-in to get this new functionality and don't forget to enable external data usage in Pilot View.
Please note, that you need Pilot View 1.70 to have this feature available.

## Linuxtrack 1.0 Beta 2 (Original)

### Overhauled the pose computing

When using three point models, you can tweak them to minimize the unwanted viewpoint movement when
panning.
### Wine bridge fix

Fixed problems in the Wine bridge that prevented Condor soaring simulator and Falcon AF
to respond to the tracking. If you experience such a problem, please reinstall the Linuxtrack-Wine plug-in.

## Linuxtrack 1.0 Beta 1 (Original)

This Linuxtrack release is the beginning of the Linuxtrack 1.0 Beta run.

### Linuxtrack requires Wine now

If you use any device from NP (TrackIR, SmartNav4), you have to have Wine installed in order to get
a firmware needed to run the device.

When the firmware is extracted, you might find TrackIR icon on your desktop - it is perfectly safe
to remove it.

Technical info: Wine is being used to unpack windows TrackIR driver and extract the firmware from it.
The extraction takes place in a temporary Wine prefix, that is removed when done.

### 64bit X-Plane plug-in

Linuxtrack now contains 64bit enabled X-Plane plug-in - it should work in both X-Plane 9 and X-Plane 10
32 and 64 bit.

### Linuxtrack supports Wine games now

By installing Wine plug-in, you enable Linuxtrack usage in TrackIR enabled windows games.
For now, 32bit games are supported only, but 64bit will be worked on soon.

### Linuxtrack preferences directory changed

Linuxtrack now stores its preferences in your home directory, under .config/linuxtrack directory.
That includes TrackIR firmware too...

### Mickey, the virtual mouse

Linuxtrack contains a virtual mouse application called mickey. It allows you to use head-tracking
instead of, or along with conventional mouse. For the moment, mickey works on Linux only, but Mac OS X
version is planned soon.