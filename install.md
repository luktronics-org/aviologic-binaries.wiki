# Install and start

Aviologic is one program file, `aviologic.exe`. There is nothing to install.

## What you need

- A Windows 10 or 11 PC (64-bit). Aviologic also runs on Linux and macOS: those builds are provided on request.
- Your Aviologic boards, connected by **Ethernet** to the same network as the PC (they do not use USB).
- A router or managed switch that gives addresses (DHCP). The boards will not work without one. See [Networking](troubleshooting-networking).

## Download

1. Open the [Releases page](https://github.com/luktronics-org/aviologic-binaries/releases).
2. Under the newest release, download `aviologic.exe`.
3. Optional: check the download. In PowerShell, in the download folder:
   ```powershell
   (Get-FileHash .\aviologic.exe -Algorithm MD5).Hash
   ```
   It must match the line for `aviologic.exe` in the release's `md5sums.txt`.

Put the file where you like, for example in a folder on your desktop.

## First start

1. Double-click `aviologic.exe`. The first start takes a few seconds.
2. Windows asks whether Aviologic may use the network. Allow it on **private networks**: without this, no board is found.

   ![Windows firewall prompt](images/firewall-prompt.png)

3. The main window opens on **Status › Avionics Interfaces**. Your boards appear within a few seconds: see [Boards](boards).

Aviologic keeps running in the system tray when you close its window. Right-click the tray icon and choose **Quit** to stop it.

![The tray icon](images/system-tray.png)

## Where your files are

| What | Where |
|---|---|
| Your configuration: boards, simulators, logic files, equipment units | `C:\Users\<you>\AppData\Local\AES-Aviologic\config` |
| Logs | `C:\Users\<you>\AppData\Local\AES-Aviologic\logs` |

The configuration folder can be moved in **Settings** (useful to keep it in a backed-up or shared folder). The logs folder cannot.

## Updating

Download the new `aviologic.exe` and replace the old one. Your configuration is kept: it is not inside the program file.

## Good to know

- Only one Aviologic runs at a time. Starting it again brings nothing new up: look for the tray icon.
- The boards' firmware is updated from Aviologic itself: see [Boards › Firmware](boards#update-a-boards-firmware).
