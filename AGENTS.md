# AGENTS.md

## Cursor Cloud specific instructions

### Project Overview

This is a Python CLI application ("Auto Clicker") that uses Selenium + Chrome to visit URLs on various Chinese content platforms to boost view counts. See `README.md` for full details.

### Running the Application

```bash
python main.py
```

Configuration files are in `config/`:
- `config.json` — runtime params (click count, intervals, headless mode, timeouts)
- `articles.json` — URL list to process
- `platforms.json` — platform definitions for URL auto-detection

### Key Gotchas

- **Missing engine files**: The `engines/__init__.py` imports platform-specific engine classes (SohuClickEngine, ToutiaoClickEngine, etc.) that were not originally present in the repo. Stub implementations have been added. Only `GenericClickEngine` is actually used by `main.py`.
- **ChromeDriver auto-download**: `webdriver-manager` automatically downloads the matching ChromeDriver on first run. This requires network access and caches the binary at `~/.wdm/`.
- **Headless mode**: Chrome runs headless by default (`config.json` → `browser.use_headless: true`). Set to `false` and ensure a display server (Xvfb) is available if you need visible browser windows.
- **Timeouts on external sites**: Some URLs may timeout during page load (30s default). This is expected behavior for external sites with heavy content or anti-bot measures.
- **No automated tests**: The repository has no test suite. Validation is done by running `python main.py` and checking the click report output.
- **No linter configured**: No linting tools (flake8, pylint, ruff, etc.) are configured in the repository.
