# Troubleshooting: Networking

This page covers the most common networking issues that prevent Aviologic from discovering or communicating with hardware boards.

---

## Table of Contents

1. [Boards are not discovered / application cannot connect](#1-boards-are-not-discovered--application-cannot-connect)
   - 1.1 [Windows Firewall blocked the application](#11-windows-firewall-blocked-the-application)
   - 1.2 [PC and boards are on different subnets](#12-pc-and-boards-are-on-different-subnets)
   - 1.3 [Network device has no DHCP server](#13-network-device-has-no-dhcp-server)
   - 1.4 [Board connected directly to the PC](#14-board-connected-directly-to-the-pc)
2. [Connection is slow or intermittent](#2-connection-is-slow-or-intermittent)
   - 2.1 [Communication is routed through Wi-Fi](#21-communication-is-routed-through-wi-fi)
3. [The network went away](#3-the-network-went-away)

---

## 1. Boards are not discovered / application cannot connect

The application uses **SSDP/UPnP** (a multicast-based protocol) to discover boards automatically. Several common network misconfigurations can silently prevent this from working.

---

### 1.1 Windows Firewall blocked the application

**Symptom:** No boards appear in the interface even though the hardware is powered and connected to the same network.

**Cause:** When Aviologic is launched for the first time, Windows Defender Firewall shows a security prompt asking whether to allow the application to access the network. If this prompt was dismissed or denied, the firewall will silently block all discovery and communication traffic.

**Fix — reset the firewall rules and re-allow the application:**

1. Close Aviologic if it is still running.
2. Open **Windows Defender Firewall with Advanced Security** (search for it in the Start menu).
3. Click **Inbound Rules** in the left panel.
4. Scroll through the list and select every entry that references `aviologic.exe`.
5. Right-click the selected entries and choose **Delete**.
6. Click **Outbound Rules** in the left panel.
7. Repeat steps 4–5 for all `aviologic.exe` entries in the outbound list.
8. Launch Aviologic again. Windows Defender will display the security prompt once more.
9. Click **Allow access** to grant the application network permissions.

> **Note:** You must click **Allow access** when the prompt appears. Clicking "Cancel" or closing the dialog without confirming will block the application again and the problem will persist.

---

### 1.2 PC and boards are on different subnets

**Symptom:** Boards have valid IP addresses (visible from another tool or a previous working setup) but never appear in Aviologic.

**Cause:** SSDP/UPnP discovery uses multicast packets that do not cross router boundaries. If the PC and the boards are assigned to different subnets (e.g. the PC is on `192.168.1.x` and the boards are on `192.168.2.x`), discovery traffic will never reach the boards.

**Fix:** Ensure the PC and all hardware boards are connected to the same local subnet. The simplest way to verify this is to check that the first three octets of the IP address are identical across all devices (e.g. all on `192.168.1.x`).

> **Note:** This typically happens when the boards are connected to a different router or a physically separate network segment from the PC. The solution is to move everything onto the same network.

---

### 1.3 Network device has no DHCP server

**Symptom:** Boards appear to power on but are never assigned an IP address and therefore cannot be discovered.

**Cause:** Aviologic boards obtain their IP addresses automatically via **DHCP**. A plain unmanaged switch does **not** provide DHCP — it only forwards Ethernet frames between devices. Without a DHCP server on the network, boards will not receive an IP address and will not respond to discovery requests.

**Fix:** Connect the boards (and the PC) through a network device that provides DHCP. A standard home Wi-Fi router with built-in DHCP covers this requirement automatically. If you are using a plain switch for extra ports, it must be connected upstream to a router or managed switch that provides DHCP to the entire segment.

```
[ Router ]  ←── provides DHCP
    │
[ Switch ]  ←── plain switch is fine here, upstream router provides DHCP
   ├── PC (running Aviologic)
   ├── Aviologic Board 1
   └── Aviologic Board 2
```

> **Warning:** A plain unmanaged switch used **without** an upstream router will not provide DHCP. Boards will fail to obtain an IP address and will not be discoverable.

---

### 1.4 Board connected directly to the PC

**Symptom:** Board is connected via an Ethernet cable directly to a port on the PC (no router or switch in between). The board is not discovered.

**Cause:** A direct PC-to-board connection has no DHCP server available on that network adapter. The board cannot obtain an IP address, so it will not respond to discovery.

**Fix options:**

- **Recommended:** Add a router or switch between the PC and the board. This is the simplest and most reliable configuration.
- **Alternative:** Run a DHCP server application on the PC and bind it to the specific Ethernet adapter that the board is connected to. Once the board receives an IP address from the PC-hosted DHCP server, discovery should work normally.

> **Note:** The built-in Windows Internet Connection Sharing (ICS) feature can act as a basic DHCP server for a single adapter. Third-party DHCP server applications offer more control if needed.

---

## 2. Connection is slow or intermittent

---

### 2.1 Communication is routed through Wi-Fi

**Symptom:** Boards are discovered and the application connects successfully, but communication is noticeably slow, laggy, or occasionally drops out.

**Cause:** If the PC connects to the network via **Wi-Fi**, then **all traffic between the PC and the boards passes over the wireless link** — even if the boards themselves are connected to the router with Ethernet cables. Wi-Fi introduces variable latency that depends on the number of wireless devices in the area, physical distance to the access point, and radio interference.

**Example of a problematic topology:**

```
[ Router / Access Point ]
    │ (Wi-Fi)         │ (Ethernet)
   PC              Aviologic Board
```

In this setup the PC ↔ Board path is: PC → Wi-Fi → Router → Ethernet → Board. The entire round trip goes through the wireless link.

**Recommended topology:**

```
[ Router ]
    │ (Ethernet)      │ (Ethernet)
   PC              Aviologic Board
```

Connecting the PC to the router (or switch) with an Ethernet cable removes the Wi-Fi hop entirely and provides the lowest and most consistent latency.

> **Tip:** If running a cable to the PC is not practical, consider a Powerline Ethernet adapter or a dedicated wired access point close to the PC as intermediate options. The goal is to ensure the PC-to-board path does not pass through a Wi-Fi link.

---

## 3. The network went away

When the cable is unplugged, Wi-Fi turns off or the PC's address changes,
Aviologic says so once in the Logs, as a warning, and waits. When the network
is back it searches for the boards again and reconnects them: there is nothing
to restart.
