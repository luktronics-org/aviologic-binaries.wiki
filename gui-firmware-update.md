# Firmware Update

The **Firmware Update** tool (Interfaces tab) allows you to upload new firmware to one or more connected hardware devices simultaneously. It is a two-step process: first select the firmware file, then select the target devices and start the upload.

![Firmware Update Overview](images/firmware-update-overview.png)

---

## Table of Contents

1. [How to Open the Firmware Update Tool](#1-how-to-open-the-firmware-update-tool)
2. [Step 1 — Select Firmware File](#2-step-1--select-firmware-file)
3. [Step 2 — Upload to Devices](#3-step-2--upload-to-devices)
4. [Performing the Update](#4-performing-the-update)
5. [Important Notes](#5-important-notes)

---

## 1. How to Open the Firmware Update Tool

Navigate to **Interfaces › Firmware Update** tab. The tool opens directly at Step 1.

---

## 2. Step 1 — Select Firmware File

Title: **"Firmware Update - Select Firmware File"**

![Firmware Update Step 1](images/firmware-update-step1.png)

### Directory Selection

| Control | Description |
|---|---|
| **Path text box** | Type the full path to the folder containing your firmware files, then press **Enter** to search |
| **Search button** | Opens a folder browser dialog to navigate to the firmware folder |

After entering or browsing to a valid folder, the firmware file list below is populated automatically.

### Firmware File List

The file list shows all `.blob` firmware files found in the selected directory. Each file is displayed with its name.

- Click a file to select it.
- Selecting a file pre-loads the firmware details for Step 2 and enables the **Next** button.

### Navigation

| Button | Action |
|---|---|
| **Next** | Advances to Step 2. Only enabled after a valid `.blob` file has been selected |

---

## 3. Step 2 — Upload to Devices

Title: **"Firmware Update - Upload to Device"**

![Firmware Update Step 2](images/firmware-update-step2.png)

### Firmware Information

A read-only table at the top confirms the details of the selected firmware file:

| Field | Description |
|---|---|
| **Name** | Firmware file name |
| **Type** | Hardware type this firmware targets |
| **Size (Bytes)** | Total file size in bytes |
| **Blocks** | Number of data blocks the upload is divided into |

> Verify that the **Type** matches the hardware product of the devices you intend to update before proceeding.

### Device List

The device list shows all connected devices that are compatible with the selected firmware and in a state ready to receive an update.

| Column | Description |
|---|---|
| **Product** | Hardware product identifier |
| **Name** | Device name as configured |
| **UUID** | Unique hardware identifier |
| **FW Ver.** | Firmware version currently installed on the device |
| **Status** | Current device status |
| **Progress** | Upload progress bar (0–100%) — animates during the update |

**Refresh List** — Click this button to re-scan for available compatible devices. Use it if a device was powered on after the tool was opened.

**Selected Devices** — A counter showing how many devices are currently selected.

**Multi-selection:** You can select multiple rows to update several devices at the same time. Use standard `Ctrl+Click` or `Shift+Click` to build a multi-selection.

---

## 4. Performing the Update

1. Review the firmware information in the table to confirm it is the correct file.
2. Click **Refresh List** to ensure all target devices are visible.
3. Select all devices you want to update (one or more).
4. Click the **Update** button.

During the upload:

- All navigation buttons (**Previous**, **Cancel**, **Update**) are disabled to prevent interruption.
- Each selected device shows an individual **progress bar** that advances as blocks are transferred.
- When a device finishes updating, its progress bar reaches 100% and its Status column updates.

After all uploads are complete, the navigation buttons re-enable and you can close the tool or start another update.

### Navigation

| Button | Action |
|---|---|
| **Previous** | Go back to Step 1 to select a different firmware file |
| **Cancel** | Exit the firmware update tool and return to the Interfaces tab |
| **Update** | Start the simultaneous firmware upload to all selected devices |

---

## 5. Important Notes

- **Do not disconnect or power off** a device while its progress bar is active. Interrupting a firmware upload may leave the device in an unrecoverable state.
- **Do not close the application** during an update.
- Only devices with a **compatible type** for the selected firmware file appear in the device list. Incompatible devices are automatically excluded.
- After a successful update, the device will reboot automatically. It will reappear in the [Avionics Interfaces](gui-status-avionics-interfaces) panel once it has reconnected.

---

## Related Pages

- [Avionics Interfaces](gui-status-avionics-interfaces) — Monitor device status after the firmware update completes
