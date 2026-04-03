# Motor DC UI - Hidden Launch Guide

## Overview

The Motor DC UI executables are already built without a terminal window (using PyInstaller's `--windowed` flag). However, if you want even more control over how the app launches, use the provided launcher scripts.

---

## macOS - Hidden Launch

### Option 1: Make Terminal Command
```bash
chmod +x launch_mac.command
```
Then double-click `launch_mac.command` - the app launches without showing any terminal.

### Option 2: Run from Terminal (App launches in background)
```bash
./dist/MotorDC_UI/MotorDC_UI &
```
The `&` sends it to background.

### Option 3: Create a Alias
Add to `~/.zshrc`:
```bash
alias motordcui='"/path/to/project/dist/MotorDC_UI/MotorDC_UI" &'
```
Then use: `motordcui` anywhere in terminal

---

## Windows - Hidden Launch

### Option 1: VBScript Launcher (Best) ⭐
Double-click: `launch_windows.vbs`

**This is the cleanest way - completely hides all windows**

### Option 2: Batch File Launcher
Double-click: `launch_windows.bat`

**Also hides the terminal, but title bar might briefly flash**

### Option 3: Python Launcher (Cross-Platform)
```cmd
.venv\Scripts\python launch_hidden.py
```
Or on macOS:
```bash
.venv/bin/python launch_hidden.py
```

**Works on both Windows and macOS if Python is in PATH**

### Option 4: Create a Shortcut
1. Right-click `dist\MotorDC_UI\MotorDC_UI.exe`
2. Select: "Send to" → "Desktop (create shortcut)"
3. Double-click the shortcut anytime

---

## Creating Desktop Shortcuts

### Windows Desktop Shortcut
1. Create shortcut to: `launch_windows.vbs`
2. Right-click shortcut → Properties
3. Change icon if desired
4. Pin to Start Menu or move to desktop
5. Double-click to launch

### macOS Application Alias
1. Open Finder
2. Go to project folder
3. Right-click `launch_mac.command`
4. Select "Add to Dock"
5. Click dock icon to launch

---

## Build Verification

The build scripts already use `--windowed` flag which creates executables that:
- ✓ Run without console window
- ✓ Don't show terminal on launch
- ✓ Close silently when app exits

---

## File Reference

| File | Purpose | OS | Method |
|------|---------|----|----|
| `launch_mac.command` | Shell launcher | macOS | Double-click |
| `launch_windows.bat` | Batch launcher | Windows | Double-click |
| `launch_windows.vbs` | VBScript launcher | Windows | Double-click |
| `launch_hidden.py` | Python launcher | Both | `python launch_hidden.py` |
| `dist/MotorDC_UI/MotorDC_UI` | Direct executable | macOS | Double-click |
| `dist\MotorDC_UI\MotorDC_UI.exe` | Direct executable | Windows | Double-click |

---

## Recommended Usage

### macOS
```bash
# Terminal: Run with background launcher
./launch_mac.command

# Or direct:
./dist/MotorDC_UI/MotorDC_UI
```

### Windows
```batch
# Double-click one of:
launch_windows.vbs      (Best - completely hidden)
launch_windows.bat      (Good - hides terminal)
dist\MotorDC_UI\MotorDC_UI.exe  (Already windowed)
```

---

## How It Works

### Windows VBScript (`launch_windows.vbs`)
- Runs the executable completely hidden
- No console window appears
- No terminal output shown
- Silent operation

### Windows Batch (`launch_windows.bat`)
- Uses `/B` flag to hide window
- Launches executable in background
- Clean, simple method

### macOS Command (`launch_mac.command`)
- Uses `&` to run in background
- Terminal closes immediately
- App runs in separate process

### Python Launcher (`launch_hidden.py`)
- Cross-platform solution
- Hides console on both Windows and macOS
- Can be used with `pythonw` on Windows

---

## Advanced: Create Shortcut with Custom Icon

### Windows
1. Create shortcut to `launch_windows.vbs`
2. Right-click → Properties
3. Click "Change Icon"
4. Select a `.ico` file
5. Click OK

### macOS
1. Select `launch_mac.command`
2. Right-click → Get Info
3. Drag icon to top-left
4. Change looks in Applications

---

## Troubleshooting

### macOS: "Permission denied"
```bash
chmod +x launch_mac.command
```

### Windows: VBScript shows pop-up
- Right-click `launch_windows.vbs` → Properties
- Uncheck "Read-only" if checked
- Try running as Administrator

### App not launching at all
1. Verify executable exists: `dist/MotorDC_UI/MotorDC_UI` (macOS) or `dist\MotorDC_UI\MotorDC_UI.exe` (Windows)
2. Try running the executable directly
3. Check that entire `_internal` folder is present

---

## Summary

✓ **Executables are already windowed** (no terminal)
✓ **Launcher scripts provide extra convenience**
✓ **Multiple options** for different preferences
✓ **Cross-platform support** available

**Recommended: Use VBScript on Windows, direct executable on macOS**

---

**Note**: The `--windowed` flag in the build scripts ensures terminal is always hidden in compiled executables. These launchers are optional convenience scripts.
