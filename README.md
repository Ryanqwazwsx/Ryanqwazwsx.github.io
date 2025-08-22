# Macro Recorder

A powerful cross-platform macro recording and playback tool that can record keyboard and mouse movements and replay them with customizable settings.

## Features

- **🎯 Record Everything**: Capture keyboard presses, mouse clicks, movements, and scrolling
- **▶️ Flexible Playback**: Play macros at different speeds (0.1x to 5x)
- **🔄 Loop Support**: Repeat macros any number of times
- **💾 Save & Load**: Save macros as JSON files for later use
- **🎨 Modern GUI**: Clean, intuitive interface built with tkinter
- **⌨️ Hotkey Support**: Use keyboard shortcuts for quick access
- **📱 Cross-Platform**: Works on macOS, Windows, and Linux

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Download the Application

Download all the files to a folder on your Mac:
- `macro_recorder.py` - Main application
- `recorder.py` - Recording module
- `player.py` - Playback module
- `requirements.txt` - Dependencies

### Step 2: Install Dependencies

Open Terminal and navigate to the folder containing the files:

```bash
cd /path/to/macro_recorder_folder
```

Install the required packages:

```bash
pip3 install -r requirements.txt
```

**Note**: On macOS, you may need to grant accessibility permissions for the application to work properly.

### Step 3: Grant Accessibility Permissions (macOS)

1. Go to **System Preferences** → **Security & Privacy** → **Privacy**
2. Select **Accessibility** from the left sidebar
3. Click the lock icon and enter your password
4. Click the **+** button and add Terminal (or your Python application)
5. Make sure the checkbox is checked

### Step 4: Run the Application

```bash
python3 macro_recorder.py
```

## Usage

### Recording a Macro

1. **Launch the application**
2. **Enter a macro name** (or use the auto-generated one)
3. **Click "Start Recording"** or press `Ctrl+R`
4. **Perform your actions** (type, click, move mouse, etc.)
5. **Click "Stop Recording"** or press `Ctrl+Shift+Q`

### Playing a Macro

1. **Load a recorded macro** (or use the one you just recorded)
2. **Adjust playback settings**:
   - **Speed**: 0.1x to 5x (1.0x is normal speed)
   - **Loop**: Check to repeat the macro
   - **Loop Count**: Number of times to repeat
3. **Click "Play Macro"** or press `Ctrl+P`
4. **Use "Stop"** or press `Escape` to stop playback

### Saving and Loading

- **Save Macro** (`Ctrl+S`): Save current macro to a JSON file
- **Load Macro** (`Ctrl+O`): Load a previously saved macro
- **Clear Macro**: Remove the current macro from memory

### Keyboard Shortcuts

| Shortcut | Action |
|----------|---------|
| `Ctrl+R` | Start/Stop Recording |
| `Ctrl+P` | Play Macro |
| `Ctrl+S` | Save Macro |
| `Ctrl+O` | Load Macro |
| `Escape` | Stop Playback |
| `Ctrl+Shift+Q` | Stop Recording (while recording) |

## File Format

Macros are saved as JSON files with the following structure:

```json
{
  "name": "My Macro",
  "created": "2024-01-15T10:30:00",
  "events": [
    {
      "type": "key",
      "action": "press",
      "key": "h",
      "delay": 0.1,
      "timestamp": 0.0
    },
    {
      "type": "mouse",
      "action": "press",
      "button": "left",
      "position": [100, 200],
      "delay": 0.05,
      "timestamp": 0.1
    }
  ]
}
```

## Troubleshooting

### Common Issues

**"Permission denied" errors:**
- Ensure Terminal has accessibility permissions
- Try running with `sudo` if necessary

**Recording not working:**
- Check that accessibility permissions are granted
- Restart the application after granting permissions
- Make sure no other applications are using the input devices

**Playback not working:**
- Ensure the target application is focused
- Check that the macro contains valid events
- Try reducing playback speed

**Dependencies not found:**
- Run `pip3 install -r requirements.txt` again
- Check Python version compatibility
- Try installing packages individually

### macOS-Specific Notes

- **Gatekeeper**: If you get a security warning, right-click the file and select "Open"
- **Accessibility**: The app requires accessibility permissions to record input
- **Python**: macOS comes with Python 2.7, but you need Python 3.7+

## Advanced Features

### Custom Hotkeys

You can modify the stop recording hotkey in `recorder.py`:

```python
# Change this line to use different keys
self.stop_hotkey = {Key.ctrl, Key.shift, KeyCode.from_char('q')}
```

### Event Filtering

The recorder automatically filters out excessive mouse movements to keep file sizes manageable. You can adjust this in `recorder.py`:

```python
# Change the threshold for mouse movement recording
if abs(x - last_pos[0]) < 5 and abs(y - last_pos[1]) < 5:
    return True
```

### Custom Key Mappings

Add custom key mappings in `player.py`:

```python
self.key_mapping = {
    'ctrl': Key.ctrl,
    'shift': Key.shift,
    # Add your custom keys here
    'custom_key': Key.f13,
}
```

## Security Considerations

- **Input Recording**: This application records all keyboard and mouse input while recording
- **File Storage**: Macros are saved as plain text JSON files
- **Permissions**: Requires accessibility access to function properly
- **Use Responsibly**: Only record macros in trusted applications

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the application.

## License

This project is open source and available under the MIT License.

## Support

If you encounter issues:

1. Check the troubleshooting section above
2. Ensure all dependencies are properly installed
3. Verify accessibility permissions are granted
4. Check the console output for error messages

---

**Happy Macro Recording! 🎉**