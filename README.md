# Discord Timestamp Generator · StampDock

**One event, every time zone.** Write a Discord announcement with timestamps that adapt to each reader’s clock.

[Download ZIP](https://github.com/vbqu/discord-timestamp-generator/archive/refs/heads/main.zip) · [MIT](LICENSE) · Built by [vbqu](https://github.com/vbqu)

![StampDock in a Chromium browser](preview.png)

## Quick start

Extract the ZIP and open **index.html** in a modern browser. All processing happens locally. The app has no external dependencies and makes no network requests. Reloading resets the workspace.

Choose a time in your computer's local zone or UTC. Changing the zone reinterprets the entered clock time. The four city previews show the start. Duration is elapsed time, including on daylight-saving transition days.

A skipped local time is rejected. For a repeated hour the browser chooses the earlier occurrence. Use UTC for the other one. Event names can contain Discord formatting or mentions. Review before posting. The app never sends a message.

## Optional Windows setup

Run **Install.cmd** from the extracted folder to install for the current user. Setup copies the page into `%LOCALAPPDATA%\Programs\StampDock` and adds a Start menu launcher. To uninstall, delete that folder and `%APPDATA%\Microsoft\Windows\Start Menu\Programs\StampDock.cmd`.

## Development

Edit **index.html** directly. To run the offline browser tests, use Python 3.10+ and Playwright.

```sh
python -m pip install playwright
python -m playwright install chromium
python test.py
```

Set `SCREENSHOT=1` to regenerate the preview or `CHROMIUM` to specify a local browser executable.
