# Getting Started

This page walks you through everything you need to get Aviologic running for the first time — from network setup to first launch.

---

## Table of Contents

1. [Requirements Checklist](#1-requirements-checklist)
2. [Operating System Support](#2-operating-system-support)
3. [Network Setup](#3-network-setup)
4. [Windows Firewall](#4-windows-firewall)
5. [First Launch & Configuration Folder](#5-first-launch--configuration-folder)
6. [Simulator Setup](#6-simulator-setup)

---

## 1. Requirements Checklist

Before starting, make sure you have:

- A PC running Windows (see [Operating System Support](#2-operating-system-support))
- The Aviologic executable (no installation required — run it directly)
- One or more Aviologic hardware boards (ARINC 429 or Synchro)
- A **router or managed switch** providing DHCP on your local network
- An **Ethernet connection** between your PC and the hardware boards (boards do not use USB)

---

## 2. Operating System Support

| Operating System | Support Level |
|---|---|
| **Windows 10 / 11** | Fully supported |
| **Linux** | Limited support |
| **macOS** | Limited support — untested |

> **Note:** All examples and screenshots in this documentation use Windows. On Linux and macOS some features may behave differently or be unavailable.

---

## 3. Network Setup

Aviologic hardware boards communicate with the PC entirely over **Ethernet**. They do not connect via USB.

### How device discovery works

The application discovers boards automatically using **SSDP/UPnP** (the same protocol used by many home network devices). This is a multicast-based broadcast — the software sends a discovery request over the local network and boards respond with their IP address and identity.

### Requirements

| Requirement | Details |
|---|---|
| **DHCP server** | The boards obtain their IP address automatically via DHCP. A home router or managed switch typically provides this. The boards **will not function** without a DHCP server on the network. |
| **Router or managed switch** | Required for multicast traffic to flow correctly between the PC and the boards. A simple unmanaged switch alone is not sufficient — it must be connected to a router or managed switch that handles DHCP. |
| **Same subnet** | The PC and all boards must be on the same local subnet (e.g. `192.168.1.x`). Boards behind a different router segment will not be discovered. |

### Typical setup

```
Internet
    │
[ Router ]  ←── provides DHCP to the whole network
    │
[ Switch ]  ←── optional, for extra ports
   ├── PC (running Aviologic)
   ├── Aviologic Board 1
   └── Aviologic Board 2
```

A home Wi-Fi router with a built-in switch (most consumer routers) works as-is — simply connect everything to the LAN ports.

---

## 4. Windows Firewall

On first launch, Windows Defender Firewall will display a security prompt asking whether to allow Aviologic to access the network.

**You must click "Allow access"** — if you click "Cancel" or "Don't allow", the application will not be able to discover or communicate with any hardware boards.

![Windows Firewall Prompt](images/firewall-prompt.png)

### If you missed the prompt

If the firewall prompt was dismissed without granting access, you can add the rule manually:

1. Open **Windows Defender Firewall with Advanced Security** (search for it in the Start menu).
2. Click **Inbound Rules** → **New Rule…**
3. Select **Program** → browse to the Aviologic executable.
4. Select **Allow the connection**.
5. Check all three profiles: **Domain**, **Private**, and **Public**.
6. Name the rule (e.g. `Aviologic`) and click **Finish**.
7. Repeat steps 2–6 for **Outbound Rules**.

Alternatively, open **PowerShell as Administrator** and run:

```powershell
New-NetFirewallRule -DisplayName "Aviologic" -Direction Inbound  -Program "C:\Path\To\aviologic.exe" -Action Allow
New-NetFirewallRule -DisplayName "Aviologic" -Direction Outbound -Program "C:\Path\To\aviologic.exe" -Action Allow
```

Replace `C:\Path\To\aviologic.exe` with the actual path to the executable.

---

## 5. First Launch & Configuration Folder

When the application runs for the first time it automatically creates a configuration folder. All settings, device configurations, logic scripts, and logs are stored there.

### Folder locations

| Operating System | Configuration Folder |
|---|---|
| **Windows** | `C:\Users\{username}\AppData\Local\AES-Aviologic\` |
| **Linux / macOS** | `~/.config/AES-Aviologic/` |

> **Tip (Windows):** To open the folder quickly, press `Win + R`, type `%LOCALAPPDATA%\AES-Aviologic` and press Enter.

### Folder structure

```
AES-Aviologic/
├── settings/
│   └── app-settings.json     ← application preferences
├── config/
│   ├── device/               ← hardware device configuration files
│   ├── sim/                  ← simulator connection configuration files
│   ├── logic/                ← logic block Python scripts
│   └── arinc/
│       └── equipment/        ← ARINC 429 equipment definition files
├── logs/                     ← application log files
└── misc/                     ← miscellaneous internal files
```

All folders are created automatically — you do not need to create them manually. You can change the configuration path later from the **Settings** tab inside the application.

---

## 6. Simulator Setup

Aviologic connects to flight simulators to exchange live avionics data. Simulator connections require per-simulator configuration (e.g. an X-Plane plugin, FSUIPC for FSX/P3D, or a network address for ProSim and PSX).

See the [Simulator Interface](gui-status-simulator) page for setup instructions for each supported simulator.
