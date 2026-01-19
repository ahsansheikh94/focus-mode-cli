# Quick Start Guide

Get up and running with Focus Mode CLI in 2 minutes!

## Installation

### Option 1: Automated Setup (Recommended)

```bash
./setup.sh
```

This will:
- Check Python installation
- Install dependencies
- Make scripts executable
- Optionally create a `focus-mode` alias

### Option 2: Manual Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Make executable (optional)
chmod +x focus_mode.py
```

## First Run

Start a 25-minute focus session:

```bash
python focus_mode.py
```

That's it! The tool will:
1. Kill Slack and Discord (if running)
2. Show a countdown timer
3. Keep them closed for 25 minutes

## Common Commands

```bash
# 30-minute session
python focus_mode.py -d 30

# Kill only Slack
python focus_mode.py --apps slack

# Kill only Discord
python focus_mode.py --apps discord

# Quiet mode (minimal output)
python focus_mode.py -q

# Show help
python focus_mode.py --help
```

## Testing

Run the test suite:

```bash
python test_runner.py
```

## Need Help?

- See [README.md](README.md) for full documentation
- See [TESTING.md](TESTING.md) for testing details
- Run `python focus_mode.py --help` for command options

## Tips

- Press `Ctrl+C` to exit early if needed
- Applications won't auto-restart after focus mode ends
- Use short durations (1-2 minutes) for testing
- The tool works best when applications are actually running

Enjoy your focused work sessions! 🎯
