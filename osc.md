# Open Sound Control (OSC)

LinuxTrack X-IR can send head tracking data over **OSC** (UDP) using **liblo**, for tools like Pure Data, SuperCollider, Max, or custom receivers.

**Upstream context:** [uglyDwarf/linuxtrack#80 — OSC output implementation](https://github.com/uglyDwarf/linuxtrack/issues/80). The path layout suggested there (e.g. `dots/3/...`) is **not** what the current code sends; use the table below.

---

## How OSC is supported

1. **Library**  
   **liblo**. When `pkg-config` finds liblo, the build defines **`OSC_SUPPORT`** (see main repo `CMakeLists.txt`: `LIBLO`, `ENABLE_OSC`).

2. **What it is *not***  
   OSC is **not** a **Linuxtrack Server / ltr_pipe** format in the GUI **Advanced** tab (uinput-abs, FlightGear, IL-2, Silent Wings, etc.). Those are separate.

3. **What it *is***  
   A helper program **`osc_server`** in the main repository: [`src/osc_server.c`](https://gitlab.com/fwfa123/linuxtrackx-ir/-/blob/main/src/osc_server.c). It uses the **liblinuxtrack** client API and sends OSC to a UDP port on **this host**. There is also **`src/osc_server_mac/`** on macOS.

4. **Build and install**  
   Install liblo dev packages, then configure with **`-DENABLE_OSC=ON`** (README “Level 5”). CMake builds **`osc_server`** and installs it next to **`ltr_pipe`**. With install prefix **`/opt`**, **`/usr/local/bin/osc_server`** is symlinked to **`/opt/bin/osc_server`** (same as **`ltr_gui`**) so **`osc_server`** is usually on your **`PATH`**.

5. **GUI**  
   The Qt app only shows **OSC support: YES/NO** in system info. There is no OSC panel in the GUI.

Further build detail: [ADVANCED_INSTALLATION_AND_DEPENDENCIES.md](https://gitlab.com/fwfa123/linuxtrackx-ir/-/blob/main/docs/technical/ADVANCED_INSTALLATION_AND_DEPENDENCIES.md).

---

## How to use it

1. Build/install with liblo and **`-DENABLE_OSC=ON`**.
2. Make sure normal tracking works (device + profile).
3. Start an OSC receiver on a **UDP port &gt; 1024**.
4. Run:

   ```bash
   osc_server 9000
   ```

   If **`osc_server`** is not found, try **`/opt/bin/osc_server`**, **`/usr/local/bin/osc_server`**, or from a source build:

   ```bash
   cd build
   ./src/osc_server 9000
   ```

   First argument = **destination port** on **localhost**. Port must be **&gt; 1024**.

5. Optional: **`osc_server <port> -q`** sends **`/quit`** to that address.

6. **Rate:** the program uses **`linuxtrack_wait(3333)`** (microseconds) in its loop—on the order of **hundreds of Hz**. This is separate from the GUI **Tracking rate (FPS)** slider (that affects the Qt tracking window, not this program).

---

## OSC message format

Bundle from **`sendPose()`** in **`osc_server.c`**:

| Path | Arguments | Meaning |
|------|-----------|--------|
| `/linuxtrack/pose` | `ffffff` (six floats) | pitch, yaw, roll, tx, ty, tz |
| `/linuxtrack/point` | `ifff` per blob | index, x, y, weight |

Paths like `/linuxtrack/head/...` in some old docs do **not** match current code.

---

## Summary

Start your OSC listener on a port, then **`osc_server <port>`** with tracking running. You get **`/linuxtrack/pose`** and **`/linuxtrack/point`**. Advanced-tab server modes are **not** OSC.
