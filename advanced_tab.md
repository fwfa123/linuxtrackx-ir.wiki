# Advanced Tab

**This tab is for special uses of Linuxtrack.** Most users should use the **Tracking Window** for starting Linuxtrack. Use the Start/Stop buttons in the Tracking Window to run head tracking for normal use.

The Advanced tab provides the Linuxtrack Server (`ltr_pipe`) controls for special output formats such as uinput-abs for AntiMicroX, FlightGear, IL-2 Shturmovik, and Silent Wings. It also provides the **OpenTrack / FreeTrack UDP** section (`ltr_udp`) for games that speak the OpenTrack UDP protocol (for example X4 Foundations). Use this tab when you need one of these specific output modes.

![Advanced tab with Linuxtrack Server and OpenTrack / FreeTrack UDP controls](images/Advanced%20tab.png)

## Linuxtrack Server Section

The Linuxtrack Server section controls the head tracking data output format and server status:

### Output Format

**Dropdown:** "Format" - Select the output format for head tracking data.

**Available formats:**

- **"uinput-abs (Antimicrox)"** - Absolute input format compatible with Antimicrox and similar tools
- **"FlightGear"** - Format for FlightGear flight simulator
- **"IL-2 Shturmovik"** - Format for IL-2 Sturmovik series
- **"Silent Wings"** - Format for Silent Wings glider simulator
- **"Default"** - Default output format

### Device Information

**Text Field:** "Device Name (Info Only)" - Shows the current device name (e.g., "tir1").

**Purpose:** Displays the virtual device name that will be created for head tracking input.

### Server Controls

**Buttons:**

- **"Start"** - Starts the Linuxtrack server to begin head tracking data output
- **"Stop"** - Stops the Linuxtrack server
- **"Pause"** - Temporarily pauses head tracking data output

### Server Status

**Status Message:** Shows the current server status (e.g., "Ready", "Running", "Paused", "Stopped").

**Purpose:** Provides real-time feedback about the Linuxtrack server state.

## OpenTrack / FreeTrack UDP

The **OpenTrack / FreeTrack UDP** section runs `ltr_udp`, which sends head-tracking pose data over UDP in an OpenTrack-compatible or FreeTrack-compatible packet format.

**Typical use:** native Linux games that wait for an OpenTrack UDP connection (default destination `127.0.0.1:4242`), such as X4 Foundations with head tracking enabled.

### Protocol and destination

- **Protocol:** OpenTrack (six little-endian doubles: X, Y, Z, Yaw, Pitch, Roll) or FreeTrack
- **IP Address:** destination IPv4 address (default `127.0.0.1`)
- **Port:** destination UDP port (default `4242`)

Translation values are sent in centimeters for OpenTrack packets. Rotation values are degrees. Prefer localhost unless you intentionally stream pose data to another machine on your network.

### UDP controls

- **Start** — starts `ltr_udp` (enabled only when tracking is already running)
- **Stop** — stops `ltr_udp`

Status text shows whether packets are being sent (for example `Sending OpenTrack data to 127.0.0.1:4242`) or `Stopped`.

You can also run the same tool from a terminal: `ltr_udp --ip=127.0.0.1 --port=4242`. See `man ltr_udp` after install.

**Credits:** Thanks to **Mike Becker** ([uap-universe](https://gitlab.com/uap-universe)) for contributing this feature (GitLab #62 / !12), based on **StarTuz**'s [linuxtrack-Qt6-Wayland](https://github.com/StarTuz/linuxtrack-Qt6-Wayland) `ltr_udp` implementation.

## Server Workflow Example

### Linuxtrack to AntiMicroX Integration

LinuxTrack includes a powerful feature that allows you to use head tracking with games that don't natively support TrackIR by using AntiMicroX to translate head movements into keyboard, mouse, or joystick inputs.

#### Prerequisites for AntiMicroX Integration

**Install AntiMicroX:** Most Linux distributions include AntiMicroX in their software repositories. Install it using your package manager or visit [https://antimicrox.github.io/](https://antimicrox.github.io/) for more information.

#### Configure Linuxtrack Server

**Launch Linuxtrack GUI:** Start the Linuxtrack GUI application first.

**Open the Advanced tab:** Switch to the Advanced tab in the main window.

**Set Output Format:** In the Linuxtrack Server section, set the Format to "uinput-abs (Antimicrox)".

**Start Server:** Click "Start" in the Linuxtrack Server section to begin joystick emulation mode.

#### Configure AntiMicroX

**Launch AntiMicroX:** Start AntiMicroX. You should see "LinuxTrack uinput-abs (Joystick 1)" appear in the device list.

![AntiMicroX interface showing Linuxtrack detected as joystick with unconfigured axes](images/Antimicrox1.png)

**Axis Mapping:** AntiMicroX will recognize the following Linuxtrack axes:

- **Axis 1:** Yaw (left/right head movement)
- **Axis 2:** Pitch (up/down head movement)
- **Axis 3:** Roll (head tilt)
- **Axis 4:** Move left/right
- **Axis 5:** Move up/down
- **Axis 6:** Move backwards/forwards

#### Gaming Examples

**Jane's Longbow 2 (PCEM):** Map Yaw and Pitch axes to number keypad keys (KP\_4/KP\_6 for yaw, KP\_8/KP\_2 for pitch). Adjust head movement speed in the game's ca.ini file.

**MechWarrior 2 (DOSBox):** Map Pitch and Yaw axes to mouse movement for torso view and targeting reticle control.

**Flight Simulators:** Map axes to joystick inputs for realistic flight control.

#### AntiMicroX Configuration Tips

**Dead Zone:** Set appropriate dead zones to prevent unwanted movement from small head motions.

**Max Zone:** Adjust maximum zone to control the sensitivity of head movements.

**Profiles:** Save different profiles for different games to quickly switch between configurations.

![AntiMicroX axis configuration dialog showing YAW axis setup with dead zone and mapping options](images/Antimicrox2.png)

**Axis Configuration:** Click on any axis to open the configuration dialog. Here you can set dead zones, maximum zones, and map the axis to keyboard keys, mouse movements, or other joystick inputs.

## Troubleshooting

**If the Linuxtrack server fails to start:** Ensure tracking is working in the Tracking Window first. The server uses the same tracking pipeline.

**If the correct output format is not selected:** Choose the format before clicking Start. Format cannot be changed while the server is running.

**If OpenTrack / FreeTrack UDP Start is disabled:** Start tracking in the Tracking Window first. `ltr_udp` requires an active tracker.

**If a game does not receive OpenTrack data:** Confirm the destination is `127.0.0.1:4242` (or the IP/port the game expects), that status shows sending, and that no other local listener is bound exclusively to that port while the game needs it.

For Wine Bridge, prerequisites, and game integration, see the [Gaming Tab](gaming_tab) and [TrackIR Firmware/Wine Integration Setup](extractor) guide.
