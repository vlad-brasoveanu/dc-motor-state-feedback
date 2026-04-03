# Motor DC UI - Executable Build Guide

This guide explains how to build standalone executables for Windows and macOS.

## Quick Start

### macOS
```bash
./build_mac.sh
```
The executable will be created in: `dist/MotorDC_UI/MotorDC_UI`

### Windows
Double-click `build_windows.bat` or run in Command Prompt:
```cmd
build_windows.bat
```
The executable will be created in: `dist\MotorDC_UI\MotorDC_UI.exe`

---

## Prerequisites

### All Platforms
- Python 3.10+ installed
- Virtual environment created: `.venv/`
- All dependencies installed (already done)

### PyInstaller
PyInstaller is already installed in the virtual environment. If needed, install with:
```bash
pip install pyinstaller
```

---

## macOS Build Details

### What's Created
- `dist/MotorDC_UI/MotorDC_UI` - Standalone executable (~150 MB)
- All dependencies bundled inside
- No Python installation needed to run

### Running the App
**Option 1: From Terminal**
```bash
./dist/MotorDC_UI/MotorDC_UI
```

**Option 2: Create a Shortcut (macOS)**
Create a simple launcher script:
```bash
#!/bin/bash
cd "$(dirname "$0")"
./dist/MotorDC_UI/MotorDC_UI
```

### Distribution (macOS)
To share the app:
1. Copy the entire `dist/MotorDC_UI` folder
2. Users can run it directly - no installation needed
3. Alternatively, create a `.dmg` (disk image) for professional distribution

---

## Windows Build Details

### What's Created
- `dist\MotorDC_UI\MotorDC_UI.exe` - Standalone executable (~150 MB)
- `dist\MotorDC_UI\_internal\` - Dependencies folder
- No Python installation needed to run

### Running the App
**Option 1: Double-click**
Simply double-click `dist\MotorDC_UI\MotorDC_UI.exe`

**Option 2: From Command Prompt**
```cmd
dist\MotorDC_UI\MotorDC_UI.exe
```

### Creating a Desktop Shortcut
1. Right-click `dist\MotorDC_UI\MotorDC_UI.exe`
2. Select "Create shortcut"
3. Move shortcut to Desktop

### Distribution (Windows)
To share the app:
1. Copy entire `dist\MotorDC_UI` folder
2. Users can run the `.exe` directly
3. Alternatively, create an installer using NSIS or InnoSetup

---

## Building on Different Platforms

### Building Windows Executable on macOS
Not directly possible with PyInstaller. Options:
1. **Recommended**: Use a Windows machine or VM to run `build_windows.bat`
2. **Alternative**: Use Docker with Windows-compatible image

### Building macOS Executable on Windows
Not directly possible. Options:
1. **Recommended**: Use a Mac machine to run `build_mac.sh`
2. **Alternative**: Use GitHub Actions for automated builds

---

## Customizing the Build

### Modify Build Scripts
Edit the build scripts to customize:
- `--name` - Change app name
- `--icon` - Add custom icon
- `--onefile` - Single file instead of directory

### macOS Icon
To add a custom icon (`.icns` file):
1. Prepare icon as `icon.icns`
2. Update `build_mac.sh`:
   ```bash
   --icon=icon.icns \
   ```

### Windows Icon
To add a custom icon (`.ico` file):
1. Prepare icon as `icon.ico`
2. Update `build_windows.bat`:
   ```batch
   --icon=icon.ico ^
   ```

---

## Troubleshooting

### Build Fails on macOS
**Issue**: "command not found: pyinstaller"
- **Solution**: Activate virtual environment: `source .venv/bin/activate`

### Build Fails on Windows
**Issue**: 'pyinstaller' is not recognized
- **Solution**: Run in Command Prompt (not PowerShell), or use full path

### Executable is Very Large
- This is normal - all dependencies are bundled
- ~150 MB is typical for PyQt5 + scipy + matplotlib

### App Won't Run
**macOS**: Try:
```bash
chmod +x dist/MotorDC_UI/MotorDC_UI
```

**Windows**: Try:
- Run as Administrator
- Disable antivirus temporarily
- Check Windows Defender SmartScreen

---

## Advanced: Full macOS App Bundle (.app)

To create the full `.app` bundle for macOS:

```bash
pyinstaller --onedir --windowed --name "MotorDC_UI" \
  --icon=None \
  --hidden-import=scipy --hidden-import=numpy --hidden-import=matplotlib \
  --hidden-import=PyQt5 \
  motor_dc_ui.py

# Create app bundle manually
mkdir -p dist/MotorDC_UI.app/Contents/MacOS
mkdir -p dist/MotorDC_UI.app/Contents/Resources

# Move executable
mv dist/MotorDC_UI/* dist/MotorDC_UI.app/Contents/MacOS/ 2>/dev/null

# Create Info.plist
cat > dist/MotorDC_UI.app/Contents/Info.plist << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleExecutable</key>
  <string>MotorDC_UI</string>
  <key>CFBundleName</key>
  <string>MotorDC_UI</string>
  <key>CFBundleVersion</key>
  <string>1.0.0</string>
  <key>CFBundleIdentifier</key>
  <string>com.pasc.motordcui</string>
  <key>NSPrincipalClass</key>
  <string>NSApplication</string>
  <key>NSHighResolutionCapable</key>
  <true/>
</dict>
</plist>
EOF
```

---

## File Structure After Build

### macOS
```
dist/
├── MotorDC_UI/
│   ├── MotorDC_UI           (executable)
│   └── _internal/           (dependencies)
```

### Windows
```
dist\
├── MotorDC_UI\
│   ├── MotorDC_UI.exe       (executable)
│   └── _internal\           (dependencies)
```

---

## Support

For issues or improvements, check:
- PyInstaller docs: https://pyinstaller.org/
- Build logs in `build/` directory
- Warnings: `build/MotorDC_UI/warn-*.txt`

---

## Clean Build

To start fresh:

**macOS**:
```bash
rm -rf build dist *.spec MotorDC_UI.spec
./build_mac.sh
```

**Windows**:
```cmd
rmdir /s /q build dist
del *.spec
build_windows.bat
```
