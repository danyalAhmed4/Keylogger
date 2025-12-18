# Keylogger

## Setup

```bash
cd keylogger
pip install -r requirements.txt
```

## Usage

### Run the Keylogger

```bash
python keylogger_demo.py
```

- Runs indefinitely until stopped
- Press `Ctrl+C` to stop
- Logs saved to `keystroke_log.txt`

### Analyze the Logs

```bash
python log_analyzer.py
```

Shows:
- Extracted text from keystrokes
- Typing statistics
- Potential sensitive data (emails, URLs, passwords)

## Project Structure

```
keylogger/
├── keylogger_demo.py    # Main keylogger script
├── log_analyzer.py      # Log analysis tool
├── keystroke_log.txt    # Generated log file (after running)
├── requirements.txt     # Python dependencies
└── README.md
```

## What Gets Captured

| Key Type | Example | Logged As |
|----------|---------|-----------|
| Letters | a, B, z | `a`, `B`, `z` |
| Numbers | 1, 2, 3 | `1`, `2`, `3` |
| Space | (space) | `[SPACE]` |
| Enter | (enter) | `[ENTER]` |
| Backspace | (backspace) | `[BACKSPACE]` |
| Tab | (tab) | `[TAB]` |
| Ctrl | (ctrl) | `[CTRL]` |
| Alt | (alt) | `[ALT]` |
| Caps Lock | (caps) | `[CAPSLOCK]` |
| Esc | (esc) | `[ESC]` |
| Delete | (delete) | `[DELETE]` |

## Sample Log Output

```
==================================================
Session Started: 2024-01-15 10:30:45
==================================================
[2024-01-15 10:30:50] Hello [SPACE] world [ENTER]
[2024-01-15 10:31:02] test@email.com [TAB] password123 [ENTER]
==================================================
Session Ended: 2024-01-15 10:31:30
==================================================
```
