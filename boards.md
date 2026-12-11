# Boards

Your boards are on **Status › Avionics Interfaces**. Aviologic finds them on
the network by itself.

![A board's page](images/board-page.png)

1. **Your boards**, with their state. Boards found but not added yet are listed under them.
2. **Summary**: how many boards are ready or need attention; **Reload all**.
3. **The selected board**: its name, type, addresses and versions, and its state on the right.
4. **The board's buttons**: see below.
5. **Overview, Details, File**: the board's tabs.
6. **The drawing**: the board, each port or channel, and what it is wired to.
7. **Configuration folder**: where the boards' files are; the button opens it.

## Add a board

1. Connect the board to your network and power it.
2. It appears under **Discovered boards, not in the inventory** within a few seconds.
3. Select it and click **Add this board**. Its set-up opens: see [ARINC 429 card](arinc-card) or [Synchro board](synchro-board).

From then on it is in your list, with a green dot when it is connected (**READY**).

Not found? See [Networking](troubleshooting-networking).

## The board's page

Select a board in the list ①. Its buttons ④:

| Button | What it does |
|---|---|
| **Find me** | Blinks the board's FIND LED, to tell it apart from the others. |
| **Edit** | Opens its set-up on the drawing: [ARINC](arinc-card) or [synchro](synchro-board). |
| **Disable / Enable** | A disabled board is not connected, even after a restart, until you enable it. |
| **Reload** | Loads its configuration file again and reconnects. |
| **Firmware…** | Updates its firmware: see below. |

Right-click a board for the same actions, **Copy UUID** and **Delete**.

### Overview

The drawing ⑥: the board with each port or channel, what it is wired to, and
its live traffic. Problems show in red. The LEDs on the drawing light as the
board's own LEDs do.

### Details

![Details](images/board-details.png)

The board's health (temperature, supply, uptime, link), each port's state and
error counts, and the board's own log.

### File

![File](images/board-file.png)

The board's configuration file, read only. **Open folder** shows it in Windows Explorer.

## Update a board's firmware

![Firmware](images/firmware-dialog.png)

1. **File**: the firmware files found, newest first, and whether one is newer than the board's.
2. **Choose…**: pick a file from another folder.
3. **Boards**: this one, and the others of the same type. Tick the ones to update.
4. **Select all**: tick them all.
5. **Update**: starts. Do not power a board off until it says it is done.

Download the firmware file (`.blob`) for your board, select the board and
click **Firmware…**, choose the file ①②, tick the boards ③ and **Update** ⑤.

Firmware this version needs: **ARI-10 v1.0.0** or newer, **SSD3-10 v3.2.0** or newer.

## Good to know

- A **WARNING** badge means the board needs attention: select it, the message is under its name.
- A board that is offline keeps its set-up: you can still edit it.
