# OptForge

Small developer CLI tools for inspecting listening ports, checking environment variables, monitoring disk usage, cleaning Python cache artifacts, controlling output volume, clearing Windows toast notifications, generating secure passwords, and generating QR codes. Most tools are cross-platform; `killNotif` is Windows-only.

Built with Python, Typer, and Rich.

## Overview

OptForge is a lightweight command-line toolkit for developers who want fast answers about the local runtime environment.

It helps you:

- inspect active TCP listeners and identify the owning process
- check whether a port is free or already in use
- test a host/port connection from the terminal
- review environment variables and runtime context
- monitor disk space and storage pressure
- remove stale Python cache artifacts from local projects, without scanning `venv` or `.venv`
- get, set, mute, and adjust the default output volume
- clear Windows toast notifications, optionally for a single app (Windows 10/11 only)
- generate random passwords with custom length and character sets, copied straight to the clipboard
- generate QR codes from URLs or text, save them as PNG, and open them automatically

## Why use OptForge?

Whether you're starting a local service, troubleshooting an app crash, checking for port collisions, or cleaning up a messy Python workspace, OptForge gives you quick terminal-based tools without opening a full IDE or browser.

Most tools are designed to be simple, fast, and cross-platform; `killNotif` is Windows-only.

## Features

### Port inspection

- list all listening TCP ports
- show the process associated with each port
- detect whether a port is free or in use
- test connectivity to a host and port
- wait until a port reaches the desired state

### Environment checks

- inspect environment variables and runtime context
- useful for debugging app configuration issues
- helpful for local setup and deployment verification

### Disk monitoring

- inspect filesystem usage and storage conditions
- identify when available disk space is running low
- support local development diagnostics

### Volume control

- read and set the default output volume
- increase or decrease the volume by a custom step
- set 100% or 0% instantly
- mute, unmute, or toggle mute
- emit JSON or stay quiet for scripting
- works on Windows, macOS, and Linux

### Python cache cleanup

- remove `__pycache__` directories and stale Python bytecode files
- skip virtual environments (`venv` and `.venv`) instead of scanning them
- help keep workspaces clean without walking dependency trees

### Windows notification cleanup (Windows only)

- clear all toast notifications from the Windows Action Center
- clear notifications from a single app by AUMID
- emit JSON or stay quiet for scripting
- requires Windows 10/11 and Windows PowerShell 5.1+
- not available on macOS or Linux; the command exits with code `3` there

### Password generation

- generate passwords with the `secrets` module (cryptographically strong)
- optional length argument, or random length between `--min` and `--max`
- toggle lowercase letters (`-l`), digits (`-n`), and special characters (`-s`)
- default character set: letters + digits + punctuation when no flag is given
- password copied to the clipboard automatically; desktop notification confirms
- middle characters masked in the terminal output; full password still goes to the clipboard

### QR code generation

- generate a QR code from a URL or any text
- save as PNG to a chosen folder or file path
- automatically pick a unique filename (`qrcode_1.png`, `qrcode_2.png`, ...) on collision
- open the saved image in the default viewer after generation
- `deleteAll` removes every `qrcode*.png` from the target folder after a confirmation delay

## Installation

Python 3.11 or newer is required.

### Install from PyPI with pipx

The recommended installation method is pipx:

```bash
pipx install optforge
```

### Install from PyPI with pip

```bash
python -m pip install optforge
```

### Install from a local clone

```bash
git clone https://github.com/cmd-3324/OptForge.git
cd OptForge
pipx install --editable .
```

## Quick start

After installation, the package exposes the following commands:

```bash
optforge --help
portcheck --help
envcheck --help
diskcheck --help
pycache-clean --help
vol --help
killNotif --help   # Windows 10/11 only
optforge killNotif --help
ranpass --help
qrme --help
```

## Platform support

| Tool | Windows | macOS | Linux |
| --- | --- | --- | --- |
| `portcheck`, `envcheck`, `diskcheck`, `pycache-clean` | Yes | Yes | Yes |
| `vol` | Yes | Yes | Yes |
| `ranpass` | Yes | Yes | Yes |
| `qrme` | Yes | Yes | Yes |
| `killNotif` | Windows 10/11 only | No | No |

`vol` uses the system mixer: Core Audio on Windows, `osascript` on macOS, and `pactl`/`wpctl`/`amixer` on Linux.

`killNotif` relies on the Windows Runtime toast notification APIs and Windows PowerShell 5.1, so it cannot run on macOS or Linux. The CLI reports a clear error and exits with code `3` instead of failing with a traceback.

## Usage examples

### Check ports

```bash
portcheck list
portcheck list --sort process
portcheck check 8000
portcheck find 5432
portcheck connect localhost 5432
portcheck wait 8000 --until free --timeout 60
```

### Inspect the environment

```bash
envcheck
```

### Check disk usage

```bash
diskcheck
```

### Control output volume

```bash
vol get
vol status
vol on 50
vol up 10
vol down 10
vol full
vol none
vol mute
vol unmute
vol toggle
```

`vol on <PERCENT>` sets an absolute level, while `vol up` and `vol down` change it relative to the current level (default step: `5`). Setting a level above `0` also unmutes the output.

Use `--json` for machine-readable output and `--quiet` to suppress output:

```bash
vol get --json
vol on 35 --json
vol toggle --json
```

### Clean Python cache files

`pycache-clean` searches a project for `__pycache__` directories and deletes them. Folders named `venv` or `.venv` are ignored so virtualenv bytecode is left alone and the scan stays fast. The legacy `pycacheClean` alias is also installed.

```bash
pycache-clean --dry-run
pycache-clean --recursive
pycache-clean --max-depth 2
```

### Clear Windows notifications

`killNotif` clears toast notifications from the Windows Action Center. It requires Windows 10/11 and Windows PowerShell 5.1+; it does not work on macOS or Linux.

```powershell
killNotif
killNotif --aumid "Microsoft.WindowsStore_8wekyb3d8bbwe!App"
killNotif --json
killNotif --quiet
```

Use `--aumid` to target one sender. `--json` prints `{"aumid": ..., "cleared": ...}`, and `--quiet` suppresses output. The command exits `0` on success, including when there was nothing to clear, and `3` when it cannot run.

### Generate passwords

`ranpass` builds a random password, copies it to the clipboard, and shows a desktop notification. Length is optional; when omitted, length is chosen randomly between `--min` and `--max`.

```bash
ranpass                 # random length, full character set
ranpass 16              # 16 characters, full character set
ranpass 12 -l -n        # letters and digits only
ranpass 20 -s           # include special characters
ranpass 12 --min 8 --max 16
```

Flags: `-l`/`--letter` (lowercase), `-n`/`--number` (digits), `-s`/`--stuff` (punctuation). With no flags, letters + digits + punctuation are used. The terminal prints the password with the middle masked (`a**********z`); the clipboard gets the full password.

### Generate QR codes

`qrme` builds a QR code from a URL or text, saves it as a PNG, and opens it in the default image viewer.

```bash
optforge qrme startup              # interactive: enter text, choose save location
optforge qrme deleteAll            # remove all qrcode*.png from the target folder
```

`startup` prompts for the content and the save path (defaults to `~/Documents`). If the path is a directory, the file is saved as `qrcode.png` inside it; an existing file gets a `_1`, `_2`, ... suffix. `deleteAll` asks for confirmation, waits 10 seconds (press `Ctrl+C` to cancel), then removes every `qrcode*.png` from the folder.

## Project structure

```text
OptForge/
├── src/
│   └── optforge/
│       ├── core/
│       ├── diskcheck/
│       ├── envcheck/
│       ├── killNotif/
│       ├── portcheck/
│       ├── pycacheclean/
│       ├── qrme/
│       ├── ranpass/
│       └── volume/
├── Makefile
├── README.md
├── pyproject.toml
├── uv.lock
├── .gitignore
└── .python-version
```

## Development

The repository uses Python packaging and a modern CLI setup.

Common commands:

```bash
make install
make lint
make format
make test
```

## Requirements

- Python 3.11+
- Typer
- Rich
- psutil
- pycaw for `vol` on Windows (installed automatically)
- `pactl`, `wpctl`, or `amixer` for `vol` on Linux
- Windows 10/11 and Windows PowerShell 5.1+ for `killNotif`
- pyperclip and plyer for `ranpass` clipboard copy and notifications (installed automatically)
- qrcode with Pillow for `qrme` PNG output (installed automatically)

All other commands work on Windows, macOS, and Linux.

## Contributing

Contributions are welcome.

1. fork the repository
2. create a feature branch
3. make your changes
4. run the relevant checks
5. open a pull request

## License

MIT. See [LICENSE](LICENSE).

## Summary

OptForge is a practical toolkit for developers working on local environments, especially when they need fast answers about ports, runtime configuration, storage health, output volume, Python project clutter, Windows notification noise, quick password generation, and QR code creation.
