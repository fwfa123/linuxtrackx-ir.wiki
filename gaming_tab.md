# Gaming Tab

The Gaming tab provides comprehensive gaming platform integration for LinuxTrack X-IR, allowing you to set up head tracking for various gaming platforms including Steam Proton, Lutris, and custom Wine prefixes. This centralized interface manages all gaming-related functionality.

![Gaming tab interface showing prerequisites, testing, and server configuration](images/gaming_tab.png)

## Prerequisites Section

Before setting up Wine Bridge integration for any gaming platform, ensure these prerequisites are met:

### TrackIR Firmware

**Status:** Shows "Installed" when TrackIR firmware is properly extracted and available.

**Install/Repair Button:** Click this button to install or repair TrackIR firmware if it's missing or corrupted. This will launch the [TrackIR Firmware/Wine Integration Setup](extractor "TrackIR Firmware/Wine Integration Setup") process.

### MFC42 Libraries

**Status:** Shows "Installed" when MFC42 libraries are properly installed for Windows game compatibility.

**Install/Repair Button:** Click this button to install or repair MFC42 libraries if they're missing. These libraries are required for most Windows games to work with TrackIR.

## Gaming Platform Installation

Once prerequisites are met, you can install Wine Bridge for your preferred gaming platform:

### Steam (Proton)

**Button:** "Steam (Proton)" - Installs Wine Bridge for Steam games running through Proton.

**What it does:** Automatically detects your Steam installation and Proton versions, then installs Wine Bridge to the appropriate location for seamless head tracking in Steam games.

### Lutris

**Button:** "Lutris" - Installs Wine Bridge for games managed by Lutris.

**What it does:** Detects your Lutris installation and Wine prefixes, then installs Wine Bridge to enable head tracking in Lutris-managed games.

### Custom Prefix

**Button:** "Custom Prefix" - Installs Wine Bridge for custom Wine prefixes not managed by Steam or Lutris.

**What it does:** Allows you to browse and select a custom Wine prefix directory where you want to install Wine Bridge for head tracking support.

### X-Plane Plugin

**Button:** "Install Xplane plugin..." - Installs the X-Plane plugin for native Linux support.

**What it does:** Installs the X-Plane plugin directly to your X-Plane installation directory for native head tracking support without Wine.

### Advanced Options

**Dropdown:** "Advanced..." - Provides additional configuration options for advanced users.

**Options include:**

- Custom Wine prefix selection

- Manual Wine Bridge installation paths

- Advanced debugging options

- Custom game detection settings

## Testing Section

The Testing section allows you to verify that Wine Bridge is working correctly with your games:

### Tester Selection

**Radio Buttons:**

- **"Tester.exe (TrackIR)"** - Uses the TrackIR tester application (recommended for most games)

- **"FT\_Tester (FreeTrack)"** - Uses the FreeTrack tester for games that support FreeTrack protocol

### Platform Selection

**Dropdown:** "Select Platform" - Choose the gaming platform you want to test.

**Available platforms:**

- Steam (Proton)

- Lutris

- Custom Wine Prefix

- Native Linux (X-Plane)

### Game Filtering

**Text Field:** "Type to filter games..." - Enter text to filter the list of available games.

**Purpose:** Helps you quickly find specific games in large libraries by typing part of the game name.

### Game Selection and Testing

**Dropdown:** "Game" - Select the specific game you want to test.

**Button:** "Run Tester" - Launches the selected game with the tester application to verify head tracking functionality.

For Linuxtrack Server (ltr_pipe) configuration and special output formats (uinput-abs, FlightGear, etc.), see the [Advanced Tab](advanced_tab) page.

## Troubleshooting

**If prerequisites show "Not Installed":** Click the "Install/Repair" buttons to install missing components.

**If Wine Bridge installation fails:** Check that Wine is properly installed and your gaming platform is correctly detected.

**If testing fails:** Ensure tracking is started (use the Tracking Window, or the Linuxtrack Server in the [Advanced Tab](advanced_tab) if using a special output format).

**If games don't detect head tracking:** Verify that the game supports TrackIR or FreeTrack, and that Wine Bridge is properly installed for your platform.

## Advanced Configuration

For advanced users, the Gaming tab provides additional configuration options through the "Advanced..." dropdown. These options allow for custom Wine prefix management, manual installation paths, and debugging settings that can help resolve complex setup issues.

For detailed information about TrackIR firmware extraction and Wine integration, see the [TrackIR Firmware/Wine Integration Setup](extractor "TrackIR Firmware/Wine Integration Setup") guide.


