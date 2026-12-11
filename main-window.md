# The main window

![The main window](images/main-window.png)

1. **The tabs**: Status, Settings, Tools, Logs, About.
2. **Status's pages**: your boards, logic files, simulators and their values.
3. **The master caution**: dark when all is well. See [below](#the-master-caution).
4. **Version**: the version you are running. Click it for [About](#about).

LukTronics, left of the master caution, opens [About](#about) too.

## The tabs

| Tab | What it is for |
|---|---|
| **Status › Avionics Interfaces** | Your boards: their state, drawings and set-up. See [Boards](boards). |
| **Status › Logic Blocks** | Your logic files, with an editor. See [Your first logic file](logic-first-file). |
| **Status › Simulator Interface** | Your simulators and the values they send. See [Simulators](simulators). |
| **Status › Vars and Datarefs** | Every label, gauge and simulator value, live. See [Vars and datarefs](vars-and-datarefs). |
| **Settings** | The configuration folder, start minimized. |
| **Tools** | The [Equipment Editor](equipment-editor). |
| **Logs** | What Aviologic reports. |
| **About** | This version, what it is built with, and what's new. |

## The master caution

![The master caution](images/master-caution.png)

1. **The master caution**: it lights when something needs you.
2. **A dot on a tab**: what is wrong is in there. Red for errors, amber for warnings, with how many.
3. **The section's own tab**: here a logic file is in error.
4. **Logs**: something was logged that you have not seen yet.

| It shows | When | Press it |
|---|---|---|
| **CAUTION** (amber) | Something new needs attention: a board asks for a firmware update, a warning was logged. | It goes out. A new warning lights it again; the dots stay while the warning is there. |
| **ERROR** (red) | A board, a logic file or a simulator is in error, or an error was logged. | It takes you to the error. It cannot be reset: it goes out once the error is fixed, and a logged error once you have seen it in **Logs**. |

ERROR wins over CAUTION. Move the mouse over it to see what is wrong.

## Settings

![Settings](images/settings.png)

1. **Configuration Path**: the folder with your boards, simulators, logic files and equipment units. Click **Browse…** to choose another.
2. **Start Minimized**: Aviologic starts in the tray, without its window.
3. **Save**. A new configuration folder is used after a restart.

The folder above it (settings and logs) is fixed.

## Tools

![Tools](images/tools.png)

1. **Open** starts the [Equipment Editor](equipment-editor).

## Logs

![Logs](images/logs.png)

1. **Copy log to clipboard**: to paste into a message when you ask for help.
2. **Export logs…**: packs all the log files into one zip file, ready to send.

The log file's path is on the left.

## About

![About](images/about.png)

1. **Version**: click it to come here.
2. **What's new**: the change log, newest first.
3. **Copy build info**: everything on this page, to paste into a message when you ask for help.
4. **Build**: the version, whether it is an official or a test release, and when it was built.
5. **Dependencies**: the versions of the main parts Aviologic is built with.

Platform shows the Python version and Windows version; Folders shows where
your configuration and logs are; Credits names the work of others in
Aviologic, such as the splash screen photo.

### What's new

![What's new](images/whats-new.png)

1. **A version**: click it to fold or unfold it. The newest is open; the others show how many changes they have.
2. **What's new**: the main changes, one line each. Each part has a colour of its own: Boards, ARINC 429, Synchro, Simulators, Logic files, App, Bugfix.
3. **For existing users**: read this before you update.
