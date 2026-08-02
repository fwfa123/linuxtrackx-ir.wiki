Gaming Tab

# Gaming Tab

The Gaming tab provides comprehensive gaming platform integration for LinuxTrack X-IR, allowing you to set up head tracking for various gaming platforms including Steam Proton, Lutris, and custom Wine prefixes. This centralized interface manages all gaming-related functionality.

| ![Gaming tab showing prerequisites, Wine Bridge installers, X-Plane plugin, and Wine prefix testing](images/gaming_tab.png) |

## Prerequisites Section

Before setting up Wine Bridge integration for any gaming platform, ensure these prerequisites are met:

### TrackIR Firmware

Status: Shows "Installed" when TrackIR firmware is properly extracted and available.

Install/Repair Button: Click this button to install or repair TrackIR firmware if it's missing or corrupted. This will launch the TrackIR Firmware/Wine Integration Setup process.

### MFC42 Libraries

Status: Shows "Installed" when MFC42 libraries are properly installed for Windows game compatibility.

Install/Repair Button: Click this button to install or repair MFC42 libraries if they're missing. These libraries are required for most Windows games to work with TrackIR.

## Gaming Platform Installation

Once prerequisites are met, you can install Wine Bridge for your preferred gaming platform. The three platform buttons (Steam, Lutris, Custom Prefix) appear under the Install Wine Bridge group heading so you can choose your platform there.

### Steam (Proton)

Button: "Steam (Proton)" - Installs Wine Bridge for Steam games running through Proton.

What it does: Automatically detects your Steam installation and Proton versions, then installs Wine Bridge to the appropriate location for seamless head tracking in Steam games.

### Lutris

Button: "Lutris" - Installs Wine Bridge for games managed by Lutris.

What it does: Detects your Lutris installation and Wine prefixes, then installs Wine Bridge to enable head tracking in Lutris-managed games.

### Custom Prefix

Button: "Custom Prefix" - Installs Wine Bridge for custom Wine prefixes not managed by Steam or Lutris.

What it does: Allows you to browse and select a custom Wine prefix directory where you want to install Wine Bridge for head tracking support.

### X-Plane Plugin

Button: "Install X-Plane plugin..." - Installs the X-Plane plugin for native Linux support.

What it does: Installs the X-Plane plugin directly to your X-Plane installation directory for native head tracking support without Wine.

## Wine Prefix Testing/Hotkeys Section

The Wine Prefix Testing/Hotkeys section allows you to verify that Wine Bridge is working correctly with your games and configure hotkey controls for head tracking:

### Wine Executable Selection

Radio Buttons:

- "Tester(TrackIR)" - Uses the TrackIR tester application (recommended for most games) to verify head tracking functionality
- "FT_Tester (FreeTrack)" - Uses the FreeTrack tester for games that support FreeTrack protocol
- "Controller(Hotkeys)" - Launches the hotkey controller utility for configuring pause/resume and recenter keyboard shortcuts. This utility allows you to control head tracking without leaving your game or application.

Note: The Controller utility is not a tester but rather a hotkey configuration tool. It enables you to pause/resume tracking and recenter the tracking position using configurable keyboard shortcuts while running Windows applications under Wine.

Prefer the Tracking Window global hotkeys when possible: Pause/Resume and Recenter in the tracking window accept both keyboard keys and joystick/HOTAS buttons directly (no AntimicroX). Those bindings work system-wide, including while a Wine/Proton game has focus. Use a spare controller button so the game can still see the same input. Your user account typically needs membership in the input group to read controller devices. See Starting the tracking for screenshots and assignment steps. Keep Wine Controller(Hotkeys) for keyboard-only binds that must live inside a specific prefix.

### Platform Selection

Dropdown: "Select Platform" - Choose the gaming platform you want to test.

Available platforms:

- Steam (Proton)
- Lutris
- Custom Wine Prefix
- Native Linux (X-Plane)

### Game Filtering

Text Field: "Type to filter games..." - Enter text to filter the list of available games.

Purpose: Helps you quickly find specific games in large libraries by typing part of the game name.

### Game Selection and Execution

Dropdown: "Game" - Select the specific game you want to test or run the controller utility with.

Button: "Run Tester" - Launches the selected Wine executable (tester or controller) in the selected game's Wine prefix. For testers, this verifies head tracking functionality. For Controller, this launches the hotkey configuration utility.

For Linuxtrack Server (ltr_pipe) configuration, OpenTrack/FreeTrack UDP Bridge (ltr_udp), and other special output formats, see the Advanced Tab.

## Troubleshooting

If prerequisites show "Not Installed": Click the "Install/Repair" buttons to install missing components.

If Wine Bridge installation fails: Check that Wine is properly installed and your gaming platform is correctly detected.

If testing fails: Ensure tracking is started (use the Tracking Window, or the Linuxtrack Server in the Advanced Tab if using a special output format). Try different testers (TrackIR or FreeTrack) to verify compatibility.

If games don't detect head tracking: Verify that the game supports TrackIR or FreeTrack, and that Wine Bridge is properly installed for your platform.

If Controller hotkeys don't work: Ensure Controller.exe is launched within the same Wine prefix as your game. The Controller utility only detects hotkeys within the prefix where it's running. Make sure tracking is started before using Controller hotkeys.

## Further Configuration

For detailed information about TrackIR firmware extraction and Wine integration, see the TrackIR Firmware/Wine Integration Setup guide. For Linuxtrack Server (ltr_pipe), OpenTrack UDP Bridge (ltr_udp), and special output formats, see the Advanced Tab.