# Focus Mode CLI 🎯

A command-line tool to help you stay focused by temporarily killing distracting applications (Slack, Discord) for a specified duration.

## Features

- 🚫 Kills Slack and Discord processes
- ⏰ Configurable focus duration (default: 25 minutes)
- 📊 Real-time progress updates
- 🔍 Status checking
- 🎛️ Selective application targeting
- 🛡️ Graceful process termination with force-kill fallback

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone or navigate to this directory:
   ```bash
   cd "Day 4 - FocusMode CLI"
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Make the script executable (optional, for direct execution):
   ```bash
   chmod +x focus_mode.py
   ```

## Usage

### Basic Usage

Start a 25-minute focus session (default):
```bash
python focus_mode.py
```

### Options

```bash
python focus_mode.py [OPTIONS]
```

**Options:**
- `-d, --duration MINUTES` - Set focus duration in minutes (default: 25)
- `--apps {slack,discord,all}` - Select which apps to kill (default: all)
- `--status` - Check if focus mode is currently active
- `-q, --quiet` - Quiet mode (minimal output)
- `-h, --help` - Show help message

### Examples

**30-minute focus session:**
```bash
python focus_mode.py -d 30
```

**Kill only Slack for 60 minutes:**
```bash
python focus_mode.py -d 60 --apps slack
```

**Kill only Discord:**
```bash
python focus_mode.py --apps discord
```

**Check status:**
```bash
python focus_mode.py --status
```

**Quiet mode (minimal output):**
```bash
python focus_mode.py -q
```

## How It Works

1. **Process Detection**: The tool scans for running processes matching Slack and Discord application names
2. **Graceful Termination**: Attempts to gracefully terminate processes first
3. **Force Kill**: If processes don't terminate, force-kills them after a short delay
4. **Timer**: Waits for the specified duration with progress updates
5. **Completion**: Focus mode completes after the timer expires

## Process Names

The tool looks for these process patterns:

- **Slack**: `Slack`, `slack`
- **Discord**: `Discord`, `discord`

## Exit Early

Press `Ctrl+C` at any time to exit focus mode early. The applications will remain closed.

## Troubleshooting

### Permission Errors

If you encounter permission errors when killing processes:
- On macOS/Linux, you may need to run with `sudo` (not recommended for security)
- The tool will skip processes it cannot access

### Applications Not Found

If applications aren't being killed:
- Ensure the applications are actually running
- Check that the process names match (you can verify with `ps aux | grep -i slack`)

### psutil Not Found

If you see an import error:
```bash
pip install psutil
```

## Limitations

- Applications will remain closed after focus mode ends (they won't auto-restart)
- The tool only kills processes, it doesn't prevent you from manually reopening applications
- Process detection relies on process names, which may vary by installation method

## Development

See [TESTING.md](TESTING.md) for testing guidelines and development information.

## License

This project is provided as-is for personal use.

## Contributing

Feel free to extend this tool with additional features:
- Auto-restart applications after focus mode
- Support for additional applications
- Configuration file support
- Desktop notifications
- Integration with productivity tools
