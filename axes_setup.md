# Tracking setup

When you have the tracking device and model set up, then you can proceed to the tracking customization.

| ![Complete Tracking setup tab showing profile header, axis list, curve editor, per-axis controls, and pose maps with numbered callouts.](images/Tracking-DetAxis.png) |

Here you can set sensitivities, response curves and filtration for each axis separately; you can also turn unwanted axes off, specify limits of each axis and so on... All this can be done separately for each target program/game. Axis curves and diagnostics are embedded directly in the Tracking setup tab — there is no separate dialog window.

## Default profile

The Default profile is quite special - when an unknown game/program is run for the first time, the Default profile is copied over as a base of the new profile.

## Profile header (region 1)

Make sure you have selected the desired profile. The always-visible header lets you do the following:

- **Profile name** dropdown — select which profile to edit.
- **Tracking rate (FPS)** sets how often head pose and the camera preview in the Tracking window are updated each second (30–120&nbsp;FPS; default 120). The value is saved per profile. Lower rates reduce CPU usage and how often games or clients receive pose updates; they do not change the camera hardware frame rate.
- **Common smoothing** slider sets the amount of smoothing applied to all axes.

## Action buttons (region 2)

- **Copy from Default Profile** copies Default profile setup to the current profile.
- **Restore axis defaults** resets all axis settings on the current profile from your **saved axis baseline** (factory values until you use **Save as axis defaults**). Editing the Default profile or any profile autosaves to that profile only; it does not update the baseline unless you save it. Tracking rate is not changed.
- **Save as axis defaults** stores the current profile's axis settings as the rollback baseline used by **Restore axis defaults**. This is separate from the **Default** profile used when new games are detected.

## Live pose (region 3)

The collapsible checkbox shows measured, curved, and filtered values for each axis in real time.

## Axis list (region 4)

Select an axis to edit: Pitch, Yaw, Roll, X Translation, Y Translation, or Z Translation. The curve editor for that axis is shown in the center of the tab.

## Curve editor (regions 5–7)

The response graph lets you edit curve points for the selected axis:

- **Curve editor** (region 5) — Graph showing Measured, Curved, and Filtered values. The curve can be edited by clicking on points; interior points can be removed with right-click, Delete key, or the Remove point button.
- **Point editing controls** (region 6) — Input (In) and output (Out) value fields for the selected curve point, plus a Remove point button. A hint above reads "Select a point to edit. Right-click or Delete removes interior points."
- **Sensitivity & Smoothing sliders** (region 7) — Sensitivity controls how responsive the axis is (Low to High). Per-axis Smoothing adds filtration beyond Common smoothing.

## Import / Export (region 8)

Import profile button imports all settings in the current profile from a file. Export profile button exports current profile to a file. These buttons are located at the bottom of the tab.

## Per-axis controls (regions 9–10)

- **Enable** (region 9) turns the axis on or off. **Invert** reverses its response direction.
- **Limits** (region 10) — For both halves of an axis you can set a separate in-game limit for Right and Left. The **Symmetrical** checkbox links them together so they share the same value; uncheck to set each side independently.

The higher the sensitivity is, the smaller head movement will be necessary for tracking. Just be careful not to set it too high — it might result in a stiff neck and other problems.

## Diagnostics

- **Live pose** (region 3, collapsible) shows measured, curved, and filtered values for each axis.
- **Pose maps** (region 11, collapsible column to the right of the curve editor) — Look, Lean, and Raise/Roll maps are stacked vertically. Each map uses a dark plot with a center crosshair, teal guide rings, and a **red flat-response region** at the middle. That red area is the flat prefix of the response curves for the map's axes (near-zero output along the curve, e.g. Look uses yaw and pitch); editing those curve points updates the overlay. Teal rings are decorative guides out to the axis limits. A green dot shows the current measured or filtered position (selectable from the drop-down). When Pose maps are collapsed, use the **Pose maps** button next to Recenter to show them again.
- **Recenter** recenters the current head pose.
- **3 Point Cap / 3 Point Clip** (documented as "three-point Cap/Clip") **head-center (pan) tuning** lives on the **Model Setup** tab, not here.

All the controls have immediate effect on the tracking, so you can directly see the impact of the change. Also note, that while it is possible to run ltr\_gui in parallel with a client program/game, it is not recommended. The tracking does work without the GUI running, unlike other popular alternatives (NP, FreeTrack, FaceTrack NoIR...).
